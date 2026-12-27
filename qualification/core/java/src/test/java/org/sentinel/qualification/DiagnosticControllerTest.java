package org.sentinel.qualification;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
class DiagnosticControllerTest {
    @Autowired MockMvc mvc;

    @Test
    void healthEndpointIsUp() throws Exception {
        mvc.perform(get("/actuator/health"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.status").value("UP"));
    }

    @Test
    void acceptsBoundedDiagnosticRequest() throws Exception {
        mvc.perform(post("/api/v1/diagnostics")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content("{\"summary\":\"synthetic telemetry is stable\"}"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.status").value("stubbed"))
                .andExpect(jsonPath("$.summary").value("synthetic telemetry is stable"));
    }

    @Test
    void rejectsBlankDiagnosticRequest() throws Exception {
        mvc.perform(post("/api/v1/diagnostics")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content("{\"summary\":\" \"}"))
                .andExpect(status().isBadRequest());
    }
}
