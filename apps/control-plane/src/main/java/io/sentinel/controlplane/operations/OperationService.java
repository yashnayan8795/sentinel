package io.sentinel.controlplane.operations;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.time.Duration;
import java.time.Instant;
import java.util.HexFormat;
import java.util.List;
import java.util.Optional;
import java.util.UUID;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.dao.EmptyResultDataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class OperationService {
    public record Operation(UUID operationId, String operationType, String target, String applicationId, String environmentId, String state,
                            int attemptCount, long fencingToken, Instant createdAt, Instant updatedAt,
                            String resultCode) { }
    public record Claim(UUID operationId, String target, int attemptNumber, long fencingToken, String workerId) { }

    private final JdbcTemplate jdbc;
    private final Duration leaseDuration;

    public OperationService(JdbcTemplate jdbc,
                            @Value("${sentinel.operations.lease-duration:PT30S}") Duration leaseDuration) {
        if (leaseDuration.isNegative() || leaseDuration.isZero()) throw new IllegalArgumentException("Operation lease must be positive");
        this.jdbc = jdbc;
        this.leaseDuration = leaseDuration;
    }

    @Transactional
    public Operation submit(String idempotencyKey, String target, String applicationId, String environmentId) {
        String fingerprint = fingerprint("platform-check", target, applicationId, environmentId);
        UUID requestedId = UUID.randomUUID();
        jdbc.update("""
                INSERT INTO sentinel.operation(operation_id, idempotency_key, request_fingerprint, operation_type, operation_target, application_id, environment_id, state)
                VALUES (?, ?, ?, 'platform-check', ?, ?, ?, 'QUEUED')
                ON CONFLICT (idempotency_key) DO NOTHING
                """, requestedId, idempotencyKey, fingerprint, target, applicationId, environmentId);
        Operation saved = jdbc.queryForObject("""
                SELECT operation_id, operation_type, operation_target, application_id, environment_id, state, attempt_count, fencing_token,
                       created_at, updated_at, result_code, request_fingerprint
                FROM sentinel.operation WHERE idempotency_key = ?
                """, OperationService::operation, idempotencyKey);
        String persistedFingerprint = jdbc.queryForObject("SELECT request_fingerprint FROM sentinel.operation WHERE operation_id = ?", String.class, saved.operationId());
        if (!fingerprint.equals(persistedFingerprint)) throw new IdempotencyConflictException();
        return saved;
    }

    @Transactional(readOnly = true)
    public Optional<Operation> find(UUID id) {
        try {
            return Optional.ofNullable(jdbc.queryForObject("""
                    SELECT operation_id, operation_type, operation_target, application_id, environment_id, state, attempt_count, fencing_token,
                           created_at, updated_at, result_code
                    FROM sentinel.operation WHERE operation_id = ?
                    """, OperationService::operation, id));
        } catch (EmptyResultDataAccessException missing) {
            return Optional.empty();
        }
    }

    @Transactional(readOnly = true)
    public List<Operation> recent() {
        return jdbc.query("""
                SELECT operation_id, operation_type, operation_target, application_id, environment_id, state, attempt_count, fencing_token,
                       created_at, updated_at, result_code
                FROM sentinel.operation ORDER BY created_at DESC, operation_id DESC LIMIT 50
                """, OperationService::operation);
    }

    @Transactional(readOnly = true)
    public List<Operation> recentForScopes(List<String> scopes) {
        List<String[]> pairs = scopes.stream().map(scope -> scope.split(":", -1))
                .filter(pair -> pair.length == 2 && pair[0].matches("[a-z0-9][a-z0-9_-]{1,63}")
                        && pair[1].matches("[a-z0-9][a-z0-9_-]{1,63}"))
                .distinct().toList();
        if (pairs.isEmpty()) return List.of();
        String predicates = String.join(" OR ", java.util.Collections.nCopies(pairs.size(),
                "(application_id = ? AND environment_id = ?)"));
        List<Object> parameters = pairs.stream().flatMap(pair -> java.util.Arrays.stream(pair)).map(value -> (Object) value).toList();
        return jdbc.query("""
                SELECT operation_id, operation_type, operation_target, application_id, environment_id, state, attempt_count, fencing_token,
                       created_at, updated_at, result_code
                FROM sentinel.operation WHERE %s ORDER BY created_at DESC, operation_id DESC LIMIT 50
                """.formatted(predicates), OperationService::operation, parameters.toArray());
    }

    @Transactional
    public Optional<Claim> claimNext(String workerId) {
        List<UUID> exhausted = jdbc.query("""
                UPDATE sentinel.operation
                SET state = 'FAILED', result_code = 'LEASE_EXPIRED_FINAL_ATTEMPT', lease_owner = NULL,
                    lease_until = NULL, updated_at = clock_timestamp()
                WHERE state = 'RUNNING' AND lease_until <= clock_timestamp() AND attempt_count >= max_attempts
                RETURNING operation_id
                """, (rs, row) -> rs.getObject("operation_id", UUID.class));
        for (UUID operationId : exhausted) {
            jdbc.update("""
                    UPDATE sentinel.operation_attempt
                    SET state = 'UNKNOWN', error_code = 'LEASE_EXPIRED_FINAL_ATTEMPT', completed_at = clock_timestamp()
                    WHERE operation_id = ? AND state = 'RUNNING'
                    """, operationId);
        }
        List<Operation> candidates = jdbc.query("""
                SELECT operation_id, operation_type, operation_target, application_id, environment_id, state, attempt_count, fencing_token,
                       created_at, updated_at, result_code
                FROM sentinel.operation
                WHERE (state = 'QUEUED' AND attempt_count < max_attempts)
                   OR (state = 'RUNNING' AND lease_until <= clock_timestamp() AND attempt_count < max_attempts)
                ORDER BY created_at, operation_id
                FOR UPDATE SKIP LOCKED LIMIT 1
                """, OperationService::operation);
        if (candidates.isEmpty()) return Optional.empty();

        Operation prior = candidates.getFirst();
        if ("RUNNING".equals(prior.state())) {
            jdbc.update("UPDATE sentinel.operation_attempt SET state = 'UNKNOWN', completed_at = clock_timestamp() WHERE operation_id = ? AND fencing_token = ? AND state = 'RUNNING'",
                    prior.operationId(), prior.fencingToken());
        }
        int nextAttempt = prior.attemptCount() + 1;
        long nextFence = prior.fencingToken() + 1;
        int updated = jdbc.update("""
                UPDATE sentinel.operation
                SET state = 'RUNNING', attempt_count = ?, fencing_token = ?, lease_owner = ?,
                    lease_until = clock_timestamp() + (? * interval '1 millisecond'), updated_at = clock_timestamp()
                WHERE operation_id = ? AND fencing_token = ?
                """, nextAttempt, nextFence, workerId, leaseDuration.toMillis(), prior.operationId(), prior.fencingToken());
        if (updated != 1) return Optional.empty();
        jdbc.update("""
                INSERT INTO sentinel.operation_attempt(operation_id, attempt_number, fencing_token, worker_id, state)
                VALUES (?, ?, ?, ?, 'RUNNING')
                """, prior.operationId(), nextAttempt, nextFence, workerId);
        return Optional.of(new Claim(prior.operationId(), prior.target(), nextAttempt, nextFence, workerId));
    }

    @Transactional
    public boolean complete(Claim claim, String resultCode) {
        int changed = jdbc.update("""
                UPDATE sentinel.operation
                SET state = 'SUCCEEDED', result_code = ?, lease_owner = NULL, lease_until = NULL, updated_at = clock_timestamp()
                WHERE operation_id = ? AND state = 'RUNNING' AND lease_owner = ? AND fencing_token = ? AND lease_until > clock_timestamp()
                """, resultCode, claim.operationId(), claim.workerId(), claim.fencingToken());
        if (changed != 1) {
            fenceAttempt(claim);
            return false;
        }
        jdbc.update("""
                UPDATE sentinel.operation_attempt SET state = 'SUCCEEDED', completed_at = clock_timestamp()
                WHERE operation_id = ? AND fencing_token = ? AND state = 'RUNNING'
                """, claim.operationId(), claim.fencingToken());
        return true;
    }

    @Transactional
    public boolean fail(Claim claim, String errorCode) {
        int changed = jdbc.update("""
                UPDATE sentinel.operation SET state = CASE WHEN attempt_count >= max_attempts THEN 'FAILED' ELSE 'QUEUED' END,
                    result_code = ?, lease_owner = NULL, lease_until = NULL, updated_at = clock_timestamp()
                WHERE operation_id = ? AND state = 'RUNNING' AND lease_owner = ? AND fencing_token = ? AND lease_until > clock_timestamp()
                """, errorCode, claim.operationId(), claim.workerId(), claim.fencingToken());
        if (changed != 1) {
            fenceAttempt(claim);
            return false;
        }
        jdbc.update("""
                UPDATE sentinel.operation_attempt SET state = 'FAILED', error_code = ?, completed_at = clock_timestamp()
                WHERE operation_id = ? AND fencing_token = ? AND state = 'RUNNING'
                """, errorCode, claim.operationId(), claim.fencingToken());
        return true;
    }

    private void fenceAttempt(Claim claim) {
        jdbc.update("""
                UPDATE sentinel.operation_attempt SET state = 'FENCED', error_code = 'STALE_FENCE', completed_at = clock_timestamp()
                WHERE operation_id = ? AND fencing_token = ? AND state = 'RUNNING'
                """, claim.operationId(), claim.fencingToken());
    }

    private static Operation operation(ResultSet rs, int ignored) throws SQLException {
        return new Operation(rs.getObject("operation_id", UUID.class), rs.getString("operation_type"),
                rs.getString("operation_target"), rs.getString("application_id"), rs.getString("environment_id"), rs.getString("state"), rs.getInt("attempt_count"),
                rs.getLong("fencing_token"), rs.getTimestamp("created_at").toInstant(),
                rs.getTimestamp("updated_at").toInstant(), rs.getString("result_code"));
    }

    private static String fingerprint(String type, String target, String applicationId, String environmentId) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256")
                    .digest((type + "\n" + target + "\n" + applicationId + "\n" + environmentId).getBytes(StandardCharsets.UTF_8)));
        } catch (NoSuchAlgorithmException impossible) {
            throw new IllegalStateException("SHA-256 is unavailable", impossible);
        }
    }

    public static final class IdempotencyConflictException extends RuntimeException { }
}
