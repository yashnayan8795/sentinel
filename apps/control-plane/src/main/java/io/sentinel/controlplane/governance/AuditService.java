package io.sentinel.controlplane.governance;

import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class AuditService {
    public record AuditEntry(long eventId, String eventType, String actorId, String requestedAction,
                             String authorizationDecision, String applicationId, String environmentId,
                             UUID operationId, UUID correlationId, String occurredAt, String outcomeCode,
                             String revisionReference, String grantReference) { }

    private final JdbcTemplate jdbc;
    public AuditService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    @Transactional
    public void append(String eventType, String actorId, String requestedAction, String decision,
                       String applicationId, String environmentId, UUID operationId, UUID correlationId,
                       String outcomeCode, String revisionReference, String grantReference) {
        jdbc.update("""
                INSERT INTO sentinel.audit_event(event_type, actor_id, requested_action, authorization_decision,
                    application_id, environment_id, operation_id, correlation_id, details, outcome_code,
                    revision_reference, grant_reference)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, '{}'::jsonb, ?, ?, ?)
                """, eventType, actorId, requestedAction, decision, applicationId, environmentId,
                operationId, correlationId, outcomeCode, revisionReference, grantReference);
    }

    @Transactional(readOnly = true)
    public List<AuditEntry> recentForScopes(List<String> scopes) {
        List<AuditEntry> entries = new ArrayList<>();
        for (String scope : scopes) {
            String[] pair = scope.split(":", 2);
            if (pair.length != 2) continue;
            entries.addAll(jdbc.query("""
                    SELECT event_id, event_type, actor_id, requested_action, authorization_decision,
                        application_id, environment_id, operation_id, correlation_id, occurred_at,
                        outcome_code, revision_reference, grant_reference
                    FROM sentinel.audit_event WHERE application_id = ? AND environment_id = ?
                    ORDER BY occurred_at DESC, event_id DESC LIMIT 100
                    """, (rs, row) -> new AuditEntry(rs.getLong("event_id"), rs.getString("event_type"),
                    rs.getString("actor_id"), rs.getString("requested_action"), rs.getString("authorization_decision"),
                    rs.getString("application_id"), rs.getString("environment_id"), rs.getObject("operation_id", UUID.class),
                    rs.getObject("correlation_id", UUID.class), rs.getTimestamp("occurred_at").toInstant().toString(),
                    rs.getString("outcome_code"), rs.getString("revision_reference"), rs.getString("grant_reference")), pair[0], pair[1]));
        }
        return entries.stream().sorted((left, right) -> right.occurredAt().compareTo(left.occurredAt())).limit(100).toList();
    }
}
