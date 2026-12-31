package io.sentinel.controlplane.platform;

import java.util.Collection;
import java.util.List;
import org.springframework.security.core.Authentication;
import org.springframework.security.oauth2.server.resource.authentication.JwtAuthenticationToken;
import org.springframework.stereotype.Component;

@Component
public class ScopeAccess {
    private static final java.util.regex.Pattern SCOPE_PAIR = java.util.regex.Pattern.compile(
            "^[a-z0-9][a-z0-9_-]{1,63}:[a-z0-9][a-z0-9_-]{1,63}$");

    public boolean permits(Authentication authentication, String applicationId, String environmentId) {
        if (!(authentication instanceof JwtAuthenticationToken jwtAuthentication)) return false;
        Object value = jwtAuthentication.getToken().getClaims().get("sentinel_scopes");
        String expected = applicationId + ":" + environmentId;
        return SCOPE_PAIR.matcher(expected).matches() && value instanceof Collection<?> scopes
                && scopes.stream().filter(String.class::isInstance).map(String.class::cast)
                .filter(scope -> SCOPE_PAIR.matcher(scope).matches()).anyMatch(expected::equals);
    }

    public List<String> scopes(Authentication authentication) {
        if (!(authentication instanceof JwtAuthenticationToken jwtAuthentication)) return List.of();
        Object value = jwtAuthentication.getToken().getClaims().get("sentinel_scopes");
        if (!(value instanceof Collection<?> scopes)) return List.of();
        return scopes.stream().filter(String.class::isInstance).map(String.class::cast)
                .filter(scope -> SCOPE_PAIR.matcher(scope).matches()).distinct().toList();
    }
}
