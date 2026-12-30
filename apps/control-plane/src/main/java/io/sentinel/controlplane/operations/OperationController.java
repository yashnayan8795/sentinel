package io.sentinel.controlplane.operations;

import java.net.URI;
import java.util.List;
import java.util.UUID;
import io.sentinel.controlplane.platform.CorrelationIdFilter;
import io.sentinel.controlplane.platform.ScopeAccess;
import io.sentinel.controlplane.governance.AuditService;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.server.ResponseStatusException;
import org.springframework.security.core.Authentication;

@RestController
@RequestMapping("/api/v1/operations")
public class OperationController {
    public record SubmitOperation(@NotBlank @Pattern(regexp = "platform-check") String operationType,
                                  @NotBlank @Pattern(regexp = "control-plane|intelligence-runtime") String target,
                                  @NotBlank @Pattern(regexp = "[a-z0-9][a-z0-9_-]{1,63}") String applicationId,
                                  @NotBlank @Pattern(regexp = "[a-z0-9][a-z0-9_-]{1,63}") String environmentId) { }
    public record OperationView(UUID operationId, String operationType, String target, String state,
                                String applicationId, String environmentId,
                                int attemptCount, long fencingToken, String createdAt, String updatedAt,
                                String resultCode, String correlationId) { }
    public record OperationList(List<OperationView> items) { }

    private final OperationService operations;
    private final OperationSubmissionService submissions;
    private final ScopeAccess scopeAccess;
    private final AuditService audit;
    public OperationController(OperationService operations, OperationSubmissionService submissions, ScopeAccess scopeAccess, AuditService audit) {
        this.operations = operations; this.submissions = submissions; this.scopeAccess = scopeAccess; this.audit = audit;
    }

    @PostMapping
    ResponseEntity<OperationView> submit(@Valid @RequestBody SubmitOperation request,
                                         @RequestHeader("Idempotency-Key") @NotBlank @jakarta.validation.constraints.Size(max = 128) String idempotencyKey,
                                         @RequestAttribute(CorrelationIdFilter.ATTRIBUTE) String correlationId,
                                         Authentication authentication) {
        if (!hasRole(authentication, "ROLE_sentinel-operator")) {
            recordDecision(authentication, "operation.submit", "denied", request.applicationId(), request.environmentId(), null, correlationId, "ROLE_REQUIRED");
            throw new ResponseStatusException(HttpStatus.FORBIDDEN);
        }
        if (!scopeAccess.permits(authentication, request.applicationId(), request.environmentId())) {
            recordDecision(authentication, "operation.submit", "denied", request.applicationId(), request.environmentId(), null, correlationId, "SCOPE_DENIED");
            throw new ResponseStatusException(HttpStatus.FORBIDDEN);
        }
        try {
            var saved = submissions.submit(idempotencyKey, request.target(), request.applicationId(), request.environmentId(),
                    authentication.getName(), UUID.fromString(correlationId));
            return ResponseEntity.accepted().location(URI.create("/api/v1/operations/" + saved.operationId()))
                    .body(view(saved, correlationId));
        } catch (OperationService.IdempotencyConflictException conflict) {
            recordDecision(authentication, "operation.submit", "denied", request.applicationId(), request.environmentId(), null, correlationId, "IDEMPOTENCY_CONFLICT");
            throw new ResponseStatusException(HttpStatus.CONFLICT);
        }
    }

    @GetMapping
    OperationList list(@RequestAttribute(CorrelationIdFilter.ATTRIBUTE) String correlationId, Authentication authentication) {
        requireRole(authentication, "ROLE_sentinel-reader", "ROLE_sentinel-operator", correlationId, "operation.list");
        for (String scope : scopeAccess.scopes(authentication)) {
            String[] pair = scope.split(":", 2);
            if (pair.length == 2) recordDecision(authentication, "operation.list", "allowed", pair[0], pair[1], null, correlationId, "READ");
        }
        return new OperationList(operations.recent().stream()
                .filter(value -> scopeAccess.permits(authentication, value.applicationId(), value.environmentId()))
                .map(value -> view(value, correlationId)).toList());
    }

    @GetMapping("/{id}")
    OperationView get(@PathVariable UUID id, @RequestAttribute(CorrelationIdFilter.ATTRIBUTE) String correlationId, Authentication authentication) {
        requireRole(authentication, "ROLE_sentinel-reader", "ROLE_sentinel-operator", correlationId, "operation.read");
        var value = operations.find(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND));
        if (!scopeAccess.permits(authentication, value.applicationId(), value.environmentId())) {
            recordDecision(authentication, "operation.read", "denied", value.applicationId(), value.environmentId(), id, correlationId, "SCOPE_DENIED");
            throw new ResponseStatusException(HttpStatus.NOT_FOUND);
        }
        recordDecision(authentication, "operation.read", "allowed", value.applicationId(), value.environmentId(), id, correlationId, "READ");
        return view(value, correlationId);
    }

    private void requireRole(Authentication authentication, String firstRole, String secondRole, String correlationId, String action) {
        if (!hasRole(authentication, firstRole) && !hasRole(authentication, secondRole)) {
            recordDecision(authentication, action, "denied", null, null, null, correlationId, "ROLE_REQUIRED");
            throw new ResponseStatusException(HttpStatus.FORBIDDEN);
        }
    }

    private void recordDecision(Authentication authentication, String action, String decision, String applicationId,
                                String environmentId, UUID operationId, String correlationId, String outcome) {
        audit.append("authorization-decision", authentication.getName(), action, decision, applicationId, environmentId,
                operationId, UUID.fromString(correlationId), outcome, null, null);
    }

    private static boolean hasRole(Authentication authentication, String role) {
        return authentication.getAuthorities().stream().anyMatch(authority -> role.equals(authority.getAuthority()));
    }

    private static OperationView view(OperationService.Operation value, String correlationId) {
        return new OperationView(value.operationId(), value.operationType(), value.target(), value.state(), value.applicationId(), value.environmentId(),
                value.attemptCount(), value.fencingToken(), value.createdAt().toString(), value.updatedAt().toString(),
                value.resultCode(), correlationId);
    }
}
