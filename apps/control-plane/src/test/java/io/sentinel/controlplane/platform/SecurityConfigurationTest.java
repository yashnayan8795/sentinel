package io.sentinel.controlplane.platform;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Instant;
import java.time.Duration;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.security.oauth2.jwt.JwtValidators;
import org.springframework.security.oauth2.jwt.JwtTimestampValidator;

class SecurityConfigurationTest {
    @Test
    void validatesIssuerAudienceAndExpirationClaims() {
        var issuerValidator = JwtValidators.createDefaultWithIssuer("https://identity.example/realms/sentinel");
        var audienceValidator = SecurityConfiguration.audienceValidator("sentinel-control-plane");
        var timestampValidator = new JwtTimestampValidator(Duration.ZERO);
        Jwt valid = token("https://identity.example/realms/sentinel", List.of("sentinel-control-plane"), Instant.now().plusSeconds(60));
        Jwt wrongIssuer = token("https://attacker.example/realms/sentinel", List.of("sentinel-control-plane"), Instant.now().plusSeconds(60));
        Jwt wrongAudience = token("https://identity.example/realms/sentinel", List.of("other-api"), Instant.now().plusSeconds(60));
        Jwt expired = token("https://identity.example/realms/sentinel", List.of("sentinel-control-plane"), Instant.now().minusSeconds(60));

        assertFalse(issuerValidator.validate(valid).hasErrors());
        assertFalse(audienceValidator.validate(valid).hasErrors());
        assertTrue(issuerValidator.validate(wrongIssuer).hasErrors());
        assertTrue(audienceValidator.validate(wrongAudience).hasErrors());
        assertTrue(timestampValidator.validate(expired).hasErrors());
    }

    @Test
    void appliesOnlyFiveSecondsOfClockSkewToExpiredTokens() {
        var validator = new JwtTimestampValidator(Duration.ofSeconds(5));
        Jwt withinSkew = token("https://identity.example/realms/sentinel", List.of("sentinel-control-plane"), Instant.now().minusSeconds(3));
        Jwt beyondSkew = token("https://identity.example/realms/sentinel", List.of("sentinel-control-plane"), Instant.now().minusSeconds(8));
        assertFalse(validator.validate(withinSkew).hasErrors());
        assertTrue(validator.validate(beyondSkew).hasErrors());
    }

    private static Jwt token(String issuer, List<String> audience, Instant expiresAt) {
        return Jwt.withTokenValue("synthetic")
                .header("alg", "RS256")
                .issuer(issuer)
                .audience(audience)
                .issuedAt(expiresAt.isBefore(Instant.now()) ? expiresAt.minusSeconds(120) : Instant.now().minusSeconds(5))
                .expiresAt(expiresAt)
                .subject("synthetic-subject")
                .build();
    }
}
