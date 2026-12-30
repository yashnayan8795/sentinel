package io.sentinel.controlplane.operations;

import io.sentinel.controlplane.governance.AuditService;
import java.util.UUID;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class OperationSubmissionService {
    private final OperationService operations;
    private final AuditService audit;

    public OperationSubmissionService(OperationService operations, AuditService audit) {
        this.operations = operations;
        this.audit = audit;
    }

    @Transactional
    public OperationService.Operation submit(String idempotencyKey, String target, String applicationId,
                                             String environmentId, String actorId, UUID correlationId) {
        var operation = operations.submit(idempotencyKey, target, applicationId, environmentId);
        audit.append("operation-submitted", actorId, "operation.submit", "allowed", applicationId,
                environmentId, operation.operationId(), correlationId, "ACCEPTED", null, null);
        return operation;
    }
}
