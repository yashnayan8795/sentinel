package org.sentinel.qualification;

import java.net.http.HttpClient;
import java.net.http.HttpTimeoutException;
import java.net.SocketTimeoutException;
import java.time.Duration;
import java.util.Map;
import java.util.concurrent.TimeoutException;
import org.springframework.beans.factory.annotation.Value;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
import org.springframework.http.client.JdkClientHttpRequestFactory;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientException;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.HttpStatusCodeException;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/v1/bridge")
public class PythonBridgeController {
    public record DiagnosticRequest(@NotBlank @Size(max = 200) String summary) {}
    public record DiagnosticResponse(String status, String summary) {}

    private final RestClient python;

    public PythonBridgeController(@Value("${proof.python.base-url:http://127.0.0.1:18081}") String baseUrl) {
        HttpClient client = HttpClient.newBuilder().version(HttpClient.Version.HTTP_1_1)
                .connectTimeout(Duration.ofSeconds(1)).build();
        JdkClientHttpRequestFactory factory = new JdkClientHttpRequestFactory(client);
        factory.setReadTimeout(Duration.ofSeconds(2));
        this.python = RestClient.builder().baseUrl(baseUrl).requestFactory(factory).build();
    }

    @PostMapping
    public DiagnosticResponse forward(@Valid @RequestBody DiagnosticRequest request) {
        try {
            DiagnosticResponse response = python.post().uri("/api/v1/diagnostics")
                    .body(Map.of("summary", request.summary()))
                    .retrieve().body(DiagnosticResponse.class);
            if (response == null || !"stubbed".equals(response.status())
                    || response.summary() == null || response.summary().isBlank()) {
                throw new ResponseStatusException(HttpStatus.BAD_GATEWAY,
                        "Qualification runtime returned an invalid response");
            }
            return response;
        } catch (ResponseStatusException exception) {
            throw exception;
        } catch (ResourceAccessException exception) {
            if (isTimeout(exception)) {
                throw new ResponseStatusException(HttpStatus.GATEWAY_TIMEOUT,
                        "Qualification runtime timed out");
            }
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                    "Qualification runtime unavailable");
        } catch (HttpStatusCodeException exception) {
            if (exception.getStatusCode().is5xxServerError()) {
                throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                        "Qualification runtime unavailable");
            }
            throw new ResponseStatusException(HttpStatus.BAD_GATEWAY,
                    "Qualification runtime returned an invalid response");
        } catch (RestClientException exception) {
            throw new ResponseStatusException(HttpStatus.BAD_GATEWAY,
                    "Qualification runtime returned an invalid response");
        }
    }

    private static boolean isTimeout(Throwable error) {
        for (Throwable current = error; current != null; current = current.getCause()) {
            if (current instanceof HttpTimeoutException || current instanceof SocketTimeoutException
                    || current instanceof TimeoutException) {
                return true;
            }
        }
        return false;
    }
}
