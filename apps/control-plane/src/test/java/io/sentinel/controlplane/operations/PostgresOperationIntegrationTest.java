package io.sentinel.controlplane.operations;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import java.util.UUID;
import java.util.concurrent.Executors;
import java.util.stream.IntStream;
import io.sentinel.controlplane.governance.AuditService;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.condition.EnabledIfEnvironmentVariable;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.dao.DataAccessException;
import org.springframework.context.annotation.Import;
import io.sentinel.controlplane.TestSecurityConfiguration;

@SpringBootTest
@ActiveProfiles("integration")
@Import(TestSecurityConfiguration.class)
@EnabledIfEnvironmentVariable(named = "SENTINEL_RUN_POSTGRES_INTEGRATION", matches = "1")
class PostgresOperationIntegrationTest {
    @Autowired OperationService operations;
    @Autowired JdbcTemplate jdbc;
    @Autowired AuditService audit;

    @BeforeEach
    void isolateIntegrationCases() {
        if (System.getenv("SENTINEL_EXPECTED_RESTART_ID") != null) return;
        jdbc.update("DELETE FROM sentinel.operation_attempt");
        jdbc.update("DELETE FROM sentinel.operation");
    }

    @Test
    void idempotencyIsPersistentAndConflictingPayloadIsRejected() {
        String key = "integration-" + UUID.randomUUID();
        var first = operations.submit(key, "control-plane", "test-app", "test-env");
        var replay = operations.submit(key, "control-plane", "test-app", "test-env");
        assertEquals(first.operationId(), replay.operationId());
        boolean conflict = false;
        try { operations.submit(key, "intelligence-runtime", "test-app", "test-env"); }
        catch (OperationService.IdempotencyConflictException expected) { conflict = true; }
        assertTrue(conflict);
        assertEquals(first.operationId(), operations.find(first.operationId()).orElseThrow().operationId());
    }

    @Test
    void concurrentWorkersHaveOneClaimAndMonotonicFencesRejectStaleCompletion() throws Exception {
        String key = "claim-" + UUID.randomUUID();
        var queued = operations.submit(key, "control-plane", "test-app", "test-env");
        try (var pool = Executors.newFixedThreadPool(8)) {
            List<OperationService.Claim> claims = IntStream.range(0, 8)
                    .mapToObj(index -> pool.submit(() -> operations.claimNext("worker-" + index)))
                    .map(future -> {
                        try { return future.get().orElse(null); }
                        catch (Exception error) { throw new RuntimeException(error); }
                    }).filter(claim -> claim != null).toList();
            assertEquals(1, claims.size());
            var first = claims.getFirst();
            jdbc.update("UPDATE sentinel.operation SET lease_until = clock_timestamp() - interval '1 second' WHERE operation_id = ?", queued.operationId());
            var recovered = operations.claimNext("recovery-worker").orElseThrow();
            assertNotEquals(first.fencingToken(), recovered.fencingToken());
            assertFalse(operations.complete(first, "STALE"));
            assertTrue(operations.complete(recovered, "CHECK_OK"));
            assertEquals("SUCCEEDED", operations.find(queued.operationId()).orElseThrow().state());
            assertEquals("UNKNOWN", jdbc.queryForObject("SELECT state FROM sentinel.operation_attempt WHERE operation_id = ? AND fencing_token = ?", String.class,
                    queued.operationId(), first.fencingToken()));
        }
    }

    @Test
    void retryBudgetIsBoundedAndRuntimeRoleIsRestricted() {
        String user = jdbc.queryForObject("SELECT current_user", String.class);
        assertEquals("sentinel_runtime", user);
        String key = "retry-" + UUID.randomUUID();
        var queued = operations.submit(key, "control-plane", "test-app", "test-env");
        for (int attempt = 0; attempt < 3; attempt++) {
            var claim = operations.claimNext("failure-worker").orElseThrow();
            assertTrue(operations.fail(claim, "CHECK_UNAVAILABLE"));
        }
        assertTrue(operations.claimNext("failure-worker").isEmpty());
        assertEquals("FAILED", operations.find(queued.operationId()).orElseThrow().state());
        assertNotNull(jdbc.queryForObject("SELECT count(*) FROM sentinel.operation_attempt WHERE operation_id = ?", Integer.class, queued.operationId()));
    }

    @Test
    void expiredFinalAttemptBecomesTerminalFailedWithUnknownAttemptOutcome() {
        String key = "expired-final-" + UUID.randomUUID();
        var queued = operations.submit(key, "control-plane", "test-app", "test-env");
        for (int attempt = 0; attempt < 2; attempt++) {
            var claim = operations.claimNext("retry-worker").orElseThrow();
            assertTrue(operations.fail(claim, "CHECK_UNAVAILABLE"));
        }
        var finalClaim = operations.claimNext("final-worker").orElseThrow();
        jdbc.update("UPDATE sentinel.operation SET lease_until = clock_timestamp() - interval '1 second' WHERE operation_id = ?", queued.operationId());

        assertTrue(operations.claimNext("recovery-worker").isEmpty());
        var failed = operations.find(queued.operationId()).orElseThrow();
        assertEquals("FAILED", failed.state());
        assertEquals("LEASE_EXPIRED_FINAL_ATTEMPT", failed.resultCode());
        assertEquals("UNKNOWN", jdbc.queryForObject("SELECT state FROM sentinel.operation_attempt WHERE operation_id = ? AND fencing_token = ?", String.class,
                queued.operationId(), finalClaim.fencingToken()));
    }

    @Test
    void scopesAreAppliedBeforeTheRecentOperationsLimit() {
        String visibleKey = "visible-old-" + UUID.randomUUID();
        var visible = operations.submit(visibleKey, "control-plane", "test-app", "test-env");
        for (int index = 0; index < 55; index++) {
            operations.submit("out-of-scope-" + UUID.randomUUID(), "control-plane", "other-app", "other-env");
        }

        var scoped = operations.recentForScopes(List.of("test-app:test-env"));
        assertEquals(1, scoped.size());
        assertEquals(visible.operationId(), scoped.getFirst().operationId());
    }

    @Test
    void realDatabaseMigrationsAndRuntimeDdlRestrictionArePresent() {
        assertEquals("sentinel_runtime", jdbc.queryForObject("SELECT current_user", String.class));
        assertTrue(jdbc.queryForObject("SELECT count(*) FROM sentinel.flyway_schema_history WHERE success", Integer.class) >= 1);
        boolean denied = false;
        try { jdbc.execute("CREATE TABLE sentinel.runtime_must_not_create (id integer)"); }
        catch (DataAccessException expected) { denied = true; }
        assertTrue(denied);
    }

    @Test
    void auditIsAttributableScopedDurableAndAppendOnlyForRuntimeRole() {
        UUID correlationId = UUID.randomUUID();
        String revision = "synthetic-revision-" + UUID.randomUUID();
        for (String[] scenario : List.of(
                new String[] {"synthetic-approval-review", "denied", "EXPIRED"},
                new String[] {"synthetic-approval-review", "allowed", "APPROVED"},
                new String[] {"synthetic-abort", "allowed", "ABORTED"},
                new String[] {"synthetic-uncertain-outcome", "denied", "UNKNOWN_OUTCOME"})) {
            audit.append(scenario[0], "oidc-subject-42", "approval.review", scenario[1],
                    "test-app", "test-env", null, correlationId, scenario[2], revision, "synthetic-grant-7");
        }
        var saved = audit.recentForScopes(List.of("test-app:test-env")).stream()
                .filter(entry -> revision.equals(entry.revisionReference())).findFirst().orElseThrow();
        assertEquals("oidc-subject-42", saved.actorId());
        assertEquals("denied", saved.authorizationDecision());
        assertEquals(correlationId, saved.correlationId());
        boolean immutable = false;
        try { jdbc.update("UPDATE sentinel.audit_event SET actor_id = 'forged' WHERE event_id = ?", saved.eventId()); }
        catch (DataAccessException expected) { immutable = true; }
        assertTrue(immutable);
        assertEquals("oidc-subject-42", jdbc.queryForObject("SELECT actor_id FROM sentinel.audit_event WHERE event_id = ?", String.class, saved.eventId()));
        assertTrue(audit.recentForScopes(List.of("other-app:development")).stream().noneMatch(entry -> revision.equals(entry.revisionReference())));
    }

    @Test
    void restartProbeRetainsStableOperationIdentity() {
        var saved = operations.submit("phase1-restart-probe", "control-plane", "test-app", "test-env");
        String expected = System.getenv("SENTINEL_EXPECTED_RESTART_ID");
        if (expected != null && !expected.isBlank()) assertEquals(UUID.fromString(expected), saved.operationId());
        System.out.println("SENTINEL_RESTART_PROBE_ID=" + saved.operationId());
    }
}
