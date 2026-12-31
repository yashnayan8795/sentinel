package io.sentinel.controlplane.intelligence;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.header;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.context.annotation.Import;
import io.sentinel.controlplane.TestSecurityConfiguration;

@SpringBootTest
@AutoConfigureMockMvc
@ActiveProfiles("test")
@Import(TestSecurityConfiguration.class)
class DiagnosticControllerTest {
    private static HttpServer runtime;
    private static ExecutorService runtimeExecutor;
    @Autowired MockMvc mvc;

    @BeforeAll
    static void startRuntime() throws IOException {
        runtime = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        runtimeExecutor = Executors.newCachedThreadPool();
        runtime.setExecutor(runtimeExecutor);
        runtime.createContext("/health/ready", exchange -> respond(exchange, 200, "{\"status\":\"UP\"}"));
        runtime.createContext("/api/v1/diagnostics", exchange -> {
            String request = new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
            if (request.contains("synthetic-unavailable")) respond(exchange, 503, "{}");
            else if (request.contains("synthetic-malformed")) respond(exchange, 200, "{broken");
            else if (request.contains("synthetic-timeout")) {
                try { Thread.sleep(1_200); } catch (InterruptedException interrupted) { Thread.currentThread().interrupt(); }
                respond(exchange, 200, "{\"apiVersion\":\"v1\",\"status\":\"stubbed\",\"summary\":\"synthetic-timeout\"}");
            } else respond(exchange, 200, "{\"apiVersion\":\"v1\",\"status\":\"stubbed\",\"summary\":\"synthetic-ok\"}");
        });
        runtime.start();
    }

    @DynamicPropertySource
    static void runtimeProperties(DynamicPropertyRegistry registry) throws IOException {
        if (runtime == null) startRuntime();
        registry.add("sentinel.intelligence-runtime.base-url", () -> "http://127.0.0.1:" + runtime.getAddress().getPort());
        registry.add("sentinel.intelligence-runtime.connect-timeout", () -> "PT0.5S");
        registry.add("sentinel.intelligence-runtime.read-timeout", () -> "PT0.5S");
    }

    @AfterAll
    static void stopRuntime() {
        if (runtime != null) runtime.stop(0);
        if (runtimeExecutor != null) runtimeExecutor.shutdownNow();
    }

    @Test
    void forwardsSyntheticRequestAndCorrelationId() throws Exception {
        mvc.perform(post("/api/v1/diagnostics").header("X-Correlation-ID", "49947249-1ca1-4db7-a00d-acec9c747945")
                        .contentType("application/json").content("{\"summary\":\"synthetic-ok\"}"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.apiVersion").value("v1"))
                .andExpect(jsonPath("$.summary").value("synthetic-ok"))
                .andExpect(header().string("X-Correlation-ID", "49947249-1ca1-4db7-a00d-acec9c747945"));
    }

    @Test
    void sanitizesMalformedAndUnavailableRuntimeResponses() throws Exception {
        mvc.perform(post("/api/v1/diagnostics").contentType("application/json").content("{\"summary\":\"synthetic-malformed\"}"))
                .andExpect(status().isBadGateway()).andExpect(jsonPath("$.code").value("UPSTREAM_FAILURE"));
        mvc.perform(post("/api/v1/diagnostics").contentType("application/json").content("{\"summary\":\"synthetic-unavailable\"}"))
                .andExpect(status().isServiceUnavailable()).andExpect(jsonPath("$.code").value("UPSTREAM_FAILURE"));
    }

    @Test
    void appliesBoundedRuntimeDeadline() throws Exception {
        mvc.perform(post("/api/v1/diagnostics").contentType("application/json").content("{\"summary\":\"synthetic-timeout\"}"))
                .andExpect(status().isGatewayTimeout()).andExpect(jsonPath("$.code").value("UPSTREAM_FAILURE"));
    }

    private static void respond(com.sun.net.httpserver.HttpExchange exchange, int status, String body) throws IOException {
        byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
        exchange.getResponseHeaders().set("Content-Type", "application/json");
        exchange.sendResponseHeaders(status, bytes.length);
        try (var stream = exchange.getResponseBody()) { stream.write(bytes); }
    }
}
