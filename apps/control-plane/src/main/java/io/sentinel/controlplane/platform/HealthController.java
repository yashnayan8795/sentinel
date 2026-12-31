package io.sentinel.controlplane.platform;

import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/health")
public final class HealthController {
    @GetMapping("/live")
    Map<String, String> live() { return Map.of("status", "UP", "version", "v1"); }

    @GetMapping("/ready")
    Map<String, String> ready() { return Map.of("status", "UP", "version", "v1"); }
}
