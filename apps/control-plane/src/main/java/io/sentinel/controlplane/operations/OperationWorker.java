package io.sentinel.controlplane.operations;

import java.util.UUID;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

@Component
@ConditionalOnProperty(prefix = "sentinel.operations", name = "worker-enabled", havingValue = "true")
public final class OperationWorker {
    private final OperationService operations;
    private final JdbcTemplate jdbc;
    private final RestClient runtime;
    private final String workerId = "control-plane-" + UUID.randomUUID();

    public OperationWorker(OperationService operations, JdbcTemplate jdbc, RestClient intelligenceRuntimeClient) {
        this.operations = operations;
        this.jdbc = jdbc;
        this.runtime = intelligenceRuntimeClient;
    }

    @Scheduled(fixedDelayString = "${sentinel.operations.poll-interval:PT1S}")
    public void processOne() {
        operations.claimNext(workerId).ifPresent(claim -> {
            try {
                if ("control-plane".equals(claim.target())) jdbc.queryForObject("SELECT 1", Integer.class);
                else runtime.get().uri("/health/ready").retrieve().toBodilessEntity();
                operations.complete(claim, "CHECK_OK");
            } catch (RuntimeException failure) {
                operations.fail(claim, "CHECK_UNAVAILABLE");
            }
        });
    }
}
