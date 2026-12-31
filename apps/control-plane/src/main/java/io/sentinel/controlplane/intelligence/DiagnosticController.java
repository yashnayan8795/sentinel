package io.sentinel.controlplane.intelligence;

import java.net.SocketTimeoutException;
import java.net.http.HttpTimeoutException;
import java.time.Duration;
import java.util.Map;
import java.util.concurrent.TimeoutException;
import io.sentinel.controlplane.platform.CorrelationIdFilter;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.client.HttpStatusCodeException;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientException;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/v1")
public final class DiagnosticController {
    public record DiagnosticRequest(@NotBlank @Size(max = 200) String summary) { }
    public record DiagnosticResponse(String apiVersion, String status, String summary) { }

    private final RestClient runtime;

    public DiagnosticController(RestClient intelligenceRuntimeClient) {
        this.runtime = intelligenceRuntimeClient;
    }

    @PostMapping("/diagnostics")
    DiagnosticResponse diagnose(@Valid @RequestBody DiagnosticRequest request,
                                @RequestAttribute(CorrelationIdFilter.ATTRIBUTE) String correlationId) {
        try {
            DiagnosticResponse response = runtime.post().uri("/api/v1/diagnostics")
                    .header(CorrelationIdFilter.HEADER, correlationId)
                    .body(Map.of("apiVersion", "v1", "summary", request.summary()))
                    .retrieve().body(DiagnosticResponse.class);
            if (response == null || !"v1".equals(response.apiVersion()) || !"stubbed".equals(response.status())
                    || response.summary() == null || response.summary().isBlank()) {
                throw new ResponseStatusException(HttpStatus.BAD_GATEWAY);
            }
            return response;
        } catch (ResponseStatusException exception) {
            throw exception;
        } catch (ResourceAccessException exception) {
            if (isTimeout(exception)) throw new ResponseStatusException(HttpStatus.GATEWAY_TIMEOUT);
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE);
        } catch (HttpStatusCodeException exception) {
            if (exception.getStatusCode().is5xxServerError()) throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE);
            throw new ResponseStatusException(HttpStatus.BAD_GATEWAY);
        } catch (RestClientException exception) {
            throw new ResponseStatusException(HttpStatus.BAD_GATEWAY);
        }
    }

    @GetMapping("/runtime/ready")
    Map<String, String> runtimeReady() {
        try {
            Map<?, ?> body = runtime.get().uri("/health/ready").retrieve().body(Map.class);
            if (body == null || !"UP".equals(body.get("status"))) throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE);
            return Map.of("status", "UP", "version", "v1");
        } catch (ResponseStatusException exception) {
            throw exception;
        } catch (RestClientException exception) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE);
        }
    }

    private static boolean isTimeout(Throwable error) {
        for (Throwable current = error; current != null; current = current.getCause()) {
            if (current instanceof HttpTimeoutException || current instanceof SocketTimeoutException || current instanceof TimeoutException) return true;
        }
        return false;
    }
}
