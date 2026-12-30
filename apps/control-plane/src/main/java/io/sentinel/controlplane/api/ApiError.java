package io.sentinel.controlplane.api;

public record ApiError(String code, String message, String correlationId) { }
