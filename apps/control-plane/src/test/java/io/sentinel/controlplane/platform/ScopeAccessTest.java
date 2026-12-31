package io.sentinel.controlplane.platform;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Instant;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.security.oauth2.server.resource.authentication.JwtAuthenticationToken;

class ScopeAccessTest {
    private final ScopeAccess scopes = new ScopeAccess();

    @Test
    void exactApplicationAndEnvironmentPairIsRequired() {
        Jwt token = Jwt.withTokenValue("synthetic")
                .header("alg", "none")
                .issuedAt(Instant.now())
                .expiresAt(Instant.now().plusSeconds(60))
                .subject("synthetic-subject")
                .claim("sentinel_scopes", List.of("alpha:development", "beta:staging"))
                .build();
        var principal = new JwtAuthenticationToken(token);
        assertTrue(scopes.permits(principal, "alpha", "development"));
        assertFalse(scopes.permits(principal, "alpha", "staging"));
        assertFalse(scopes.permits(principal, "other", "development"));
    }

    @Test
    void missingScopeClaimOrPrincipalDeniesAccess() {
        Jwt token = Jwt.withTokenValue("synthetic").header("alg", "none")
                .issuedAt(Instant.now()).expiresAt(Instant.now().plusSeconds(60)).subject("synthetic").build();
        assertFalse(scopes.permits(new JwtAuthenticationToken(token), "alpha", "development"));
        assertFalse(scopes.permits(null, "alpha", "development"));
    }
}
