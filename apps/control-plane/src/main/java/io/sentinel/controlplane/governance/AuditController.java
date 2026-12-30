package io.sentinel.controlplane.governance;

import io.sentinel.controlplane.platform.CorrelationIdFilter;
import io.sentinel.controlplane.platform.ScopeAccess;
import java.util.List;
import java.util.UUID;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/v1/audit")
public class AuditController {
    private final AuditService audit;
    private final ScopeAccess scopeAccess;
    public AuditController(AuditService audit, ScopeAccess scopeAccess) { this.audit = audit; this.scopeAccess = scopeAccess; }

    @GetMapping
    List<AuditService.AuditEntry> recent(Authentication authentication,
                                         @RequestAttribute(CorrelationIdFilter.ATTRIBUTE) String correlationId) {
        boolean auditor = authentication.getAuthorities().stream().anyMatch(value -> value.getAuthority().equals("ROLE_sentinel-auditor"));
        if (!auditor) {
            audit.append("authorization-decision", authentication.getName(), "audit.read", "denied", null, null,
                    null, UUID.fromString(correlationId), "AUDITOR_ROLE_REQUIRED", null, null);
            throw new ResponseStatusException(HttpStatus.FORBIDDEN);
        }
        List<String> scopes = scopeAccess.scopes(authentication);
        for (String scope : scopes) {
            String[] pair = scope.split(":", 2);
            if (pair.length == 2) audit.append("authorization-decision", authentication.getName(), "audit.read", "allowed",
                    pair[0], pair[1], null, UUID.fromString(correlationId), "READ", null, null);
        }
        return audit.recentForScopes(scopes);
    }
}
