package io.sentinel.controlplane.api;

import io.sentinel.controlplane.platform.CorrelationIdFilter;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.MissingRequestHeaderException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import org.springframework.web.server.ResponseStatusException;

@RestControllerAdvice
public final class ApiExceptionHandler {
    @ExceptionHandler(ResponseStatusException.class)
    ResponseEntity<ApiError> status(ResponseStatusException exception, HttpServletRequest request) {
        HttpStatus status = HttpStatus.valueOf(exception.getStatusCode().value());
        String code = status.is5xxServerError() ? "UPSTREAM_FAILURE" : "REQUEST_REJECTED";
        String message = status.is5xxServerError() ? "The requested service is unavailable." : "The request could not be completed.";
        return ResponseEntity.status(status).body(new ApiError(code, message, correlationId(request)));
    }

    @ExceptionHandler(MethodArgumentNotValidException.class)
    ResponseEntity<ApiError> validation(MethodArgumentNotValidException ignored, HttpServletRequest request) {
        return ResponseEntity.badRequest().body(new ApiError("INVALID_REQUEST", "The request is invalid.", correlationId(request)));
    }

    @ExceptionHandler(MissingRequestHeaderException.class)
    ResponseEntity<ApiError> missingHeader(MissingRequestHeaderException ignored, HttpServletRequest request) {
        return ResponseEntity.badRequest().body(new ApiError("INVALID_REQUEST", "The request is invalid.", correlationId(request)));
    }

    @ExceptionHandler(Exception.class)
    ResponseEntity<ApiError> unexpected(Exception ignored, HttpServletRequest request) {
        return ResponseEntity.internalServerError().body(new ApiError("INTERNAL_ERROR", "The request could not be completed.", correlationId(request)));
    }

    private static String correlationId(HttpServletRequest request) {
        Object id = request.getAttribute(CorrelationIdFilter.ATTRIBUTE);
        return id instanceof String value ? value : "unknown";
    }
}
