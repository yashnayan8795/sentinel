package org.sentinel.qualification;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/diagnostics")
public class DiagnosticController {
    public record DiagnosticRequest(@NotBlank @Size(max = 200) String summary) {}
    public record DiagnosticResponse(String status, String summary) {}

    @PostMapping
    @ResponseStatus(HttpStatus.OK)
    public DiagnosticResponse diagnose(@Valid @RequestBody DiagnosticRequest request) {
        return new DiagnosticResponse("stubbed", request.summary());
    }
}
