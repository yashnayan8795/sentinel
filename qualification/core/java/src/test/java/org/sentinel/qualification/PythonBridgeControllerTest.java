package org.sentinel.qualification;

import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.atomic.AtomicReference;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;

import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@AutoConfigureMockMvc
class PythonBridgeControllerTest {
    private static HttpServer downstream;
    private static final AtomicReference<String> mode = new AtomicReference<>("success");

    @Autowired MockMvc mvc;

    @BeforeAll
    static void startDownstream() throws IOException {
        if (downstream != null) return;
        downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        downstream.createContext("/api/v1/diagnostics", exchange -> {
            String body = new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
            if (mode.get().equals("timeout")) {
                try { Thread.sleep(2500); } catch (InterruptedException interrupted) {
                    Thread.currentThread().interrupt();
                }
            }
            String response = mode.get().equals("malformed")
                    ? "{bad-json"
                    : "{\"status\":\"stubbed\",\"summary\":\"synthetic bridge\"}";
            byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", "application/json");
            exchange.sendResponseHeaders(200, bytes.length);
            exchange.getResponseBody().write(bytes);
            exchange.close();
        });
        downstream.start();
    }

    @DynamicPropertySource
    static void downstreamUrl(DynamicPropertyRegistry registry) {
        registry.add("proof.python.base-url", () -> {
            if (downstream == null) {
                try { startDownstream(); } catch (IOException error) { throw new IllegalStateException(error); }
            }
            return "http://127.0.0.1:" + downstream.getAddress().getPort();
        });
    }

    @AfterAll
    static void stopDownstream() {
        if (downstream != null) downstream.stop(0);
    }

    @Test
    void forwardsValidSyntheticRequest() throws Exception {
        mode.set("success");
        mvc.perform(post("/api/v1/bridge").contentType(MediaType.APPLICATION_JSON)
                        .content("{\"summary\":\"synthetic bridge\"}"))
                .andExpect(status().isOk());
    }

    @Test
    void rejectsNullBlankAndOversizedSummariesBeforeForwarding() throws Exception {
        mvc.perform(post("/api/v1/bridge").contentType(MediaType.APPLICATION_JSON).content("{}"))
                .andExpect(status().isBadRequest());
        mvc.perform(post("/api/v1/bridge").contentType(MediaType.APPLICATION_JSON)
                        .content("{\"summary\":\"  \"}"))
                .andExpect(status().isBadRequest());
        mvc.perform(post("/api/v1/bridge").contentType(MediaType.APPLICATION_JSON)
                        .content("{\"summary\":\"" + "x".repeat(201) + "\"}"))
                .andExpect(status().isBadRequest());
    }

    @Test
    void mapsMalformedDownstreamResponseToBadGateway() throws Exception {
        mode.set("malformed");
        mvc.perform(post("/api/v1/bridge").contentType(MediaType.APPLICATION_JSON)
                        .content("{\"summary\":\"synthetic bridge\"}"))
                .andExpect(status().isBadGateway());
    }

    @Test
    void mapsDownstreamTimeoutToGatewayTimeout() throws Exception {
        mode.set("timeout");
        mvc.perform(post("/api/v1/bridge").contentType(MediaType.APPLICATION_JSON)
                        .content("{\"summary\":\"synthetic bridge\"}"))
                .andExpect(status().isGatewayTimeout());
    }

    @Test
    void mapsUnavailableDownstreamToServiceUnavailable() throws Exception {
        var controller = new PythonBridgeController("http://127.0.0.1:1");
        var request = new PythonBridgeController.DiagnosticRequest("synthetic bridge");
        var exception = assertThrows(org.springframework.web.server.ResponseStatusException.class,
                () -> controller.forward(request));
        org.junit.jupiter.api.Assertions.assertEquals(503, exception.getStatusCode().value());
    }
}
