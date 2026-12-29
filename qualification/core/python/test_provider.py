import json
import threading
import time

import httpx
import pytest
from fastapi.testclient import TestClient

import app as app_module
from provider import (
    DiagnosticRequest,
    OllamaProvider,
    ProviderMalformedResponse,
    ProviderTimeout,
    ProviderUnavailable,
)
from pydantic import ValidationError

api_client = TestClient(app_module.app)


def envelope(content: object) -> dict[str, object]:
    return {"message": {"content": json.dumps(content)}}


def valid_result() -> dict[str, object]:
    return {
        "status": "complete",
        "findings": [
            {"category": "observation", "statement": "Latency increased.", "evidence_indices": [0]},
            {"category": "unknown", "statement": "Cause is not established.", "evidence_indices": []},
        ],
        "limitations": "Synthetic evidence only.",
    }


def test_success_is_structured_and_request_is_bounded() -> None:
    captured: dict[str, object] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured.update(json.loads(request.content))
        return httpx.Response(200, json=envelope(valid_result()))

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        provider = OllamaProvider(client=client, model="qwen3:4b", timeout_seconds=2)
        result = provider.diagnose(
            DiagnosticRequest(summary="Synthetic service latency increased", evidence=["p95 +20%"])
        )

    assert result.findings[0].evidence_indices == [0]
    assert captured["stream"] is False
    assert captured["keep_alive"] == 0
    assert captured["options"] == {"num_ctx": 2048, "num_predict": 256, "temperature": 0}
    assert captured["format"]["properties"]["findings"]


@pytest.mark.parametrize("body", [{"message": {}}, {"message": {"content": "not json"}}])
def test_malformed_envelope_or_json_is_rejected(body: dict[str, object]) -> None:
    transport = httpx.MockTransport(lambda request: httpx.Response(200, json=body))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client)
        with pytest.raises(ProviderMalformedResponse):
            provider.diagnose(DiagnosticRequest(summary="synthetic", evidence=["sample"]))


def test_schema_violation_is_rejected() -> None:
    transport = httpx.MockTransport(lambda request: httpx.Response(200, json=envelope({"status": "wrong"})))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client)
        with pytest.raises(ProviderMalformedResponse):
            provider.diagnose(DiagnosticRequest(summary="synthetic"))


def test_out_of_range_evidence_reference_is_rejected() -> None:
    invalid = valid_result()
    invalid["findings"][0]["evidence_indices"] = [2]
    transport = httpx.MockTransport(lambda request: httpx.Response(200, json=envelope(invalid)))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client)
        with pytest.raises(ProviderMalformedResponse):
            provider.diagnose(DiagnosticRequest(summary="synthetic", evidence=["only one"]))


def test_evidence_budgets_reject_oversized_inputs_before_provider_call() -> None:
    with pytest.raises(ValidationError, match="512 characters"):
        DiagnosticRequest(summary="synthetic", evidence=["x" * 513])
    with pytest.raises(ValidationError, match="2048 characters"):
        DiagnosticRequest(summary="synthetic", evidence=["x" * 512] * 5)
    with pytest.raises(ValidationError, match="blank"):
        DiagnosticRequest(summary="synthetic", evidence=["  "])


def test_http_api_rejects_oversized_evidence_before_provider_construction(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    called = False

    def provider_must_not_be_constructed() -> None:
        nonlocal called
        called = True
        raise AssertionError("oversized evidence reached provider construction")

    monkeypatch.setattr(app_module, "OllamaProvider", provider_must_not_be_constructed)
    response = api_client.post(
        "/api/v1/model-diagnostics",
        json={"summary": "synthetic", "evidence": ["x" * 513]},
    )
    assert response.status_code == 422
    assert called is False


@pytest.mark.parametrize(
    "finding",
    [
        {"category": "observation", "statement": "Observed", "evidence_indices": ["0"]},
        {"category": "observation", "statement": "Observed", "evidence_indices": [True]},
        {"category": "observation", "statement": "   ", "evidence_indices": [0]},
        {"category": "observation", "statement": "Observed", "evidence_indices": []},
    ],
)
def test_strict_semantic_output_validation_rejects_coercions_and_ungrounded_observation(finding: dict[str, object]) -> None:
    result = {"status": "complete", "findings": [finding], "limitations": "Synthetic only."}
    transport = httpx.MockTransport(lambda request: httpx.Response(200, json=envelope(result)))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client)
        with pytest.raises(ProviderMalformedResponse):
            provider.diagnose(DiagnosticRequest(summary="synthetic", evidence=["sample"]))


def test_blank_limitations_are_rejected() -> None:
    result = valid_result()
    result["limitations"] = "   "
    transport = httpx.MockTransport(lambda request: httpx.Response(200, json=envelope(result)))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client)
        with pytest.raises(ProviderMalformedResponse):
            provider.diagnose(DiagnosticRequest(summary="synthetic", evidence=["sample"]))


def test_timeout_is_distinguished() -> None:
    transport = httpx.MockTransport(lambda request: (_ for _ in ()).throw(httpx.ReadTimeout("slow")))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client, timeout_seconds=1)
        with pytest.raises(ProviderTimeout):
            provider.diagnose(DiagnosticRequest(summary="synthetic"))


def test_unavailable_provider_is_distinguished() -> None:
    transport = httpx.MockTransport(lambda request: httpx.Response(503))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client)
        with pytest.raises(ProviderUnavailable):
            provider.diagnose(DiagnosticRequest(summary="synthetic"))


def test_remote_protocol_failure_is_sanitized() -> None:
    transport = httpx.MockTransport(lambda request: (_ for _ in ()).throw(httpx.RemoteProtocolError("broken")))
    with httpx.Client(transport=transport) as client:
        provider = OllamaProvider(client=client)
        with pytest.raises(ProviderUnavailable, match="provider unavailable") as captured:
            provider.diagnose(DiagnosticRequest(summary="synthetic"))
    assert "broken" not in str(captured.value)


@pytest.mark.parametrize(
    ("error", "expected_status"),
    [
        (ProviderUnavailable("offline"), 503),
        (ProviderTimeout("slow"), 504),
        (ProviderMalformedResponse("invalid"), 502),
    ],
)
def test_api_maps_provider_failures_to_generic_http_status(
    monkeypatch: pytest.MonkeyPatch, error: Exception, expected_status: int
) -> None:
    class FailingProvider:
        def diagnose(self, request: DiagnosticRequest) -> None:
            raise error

        def close(self) -> None:
            pass

    monkeypatch.setattr(app_module, "OllamaProvider", FailingProvider)
    response = api_client.post(
        "/api/v1/model-diagnostics",
        json={"summary": "synthetic", "evidence": ["bounded fixture"]},
    )
    assert response.status_code == expected_status
    assert "provider" in response.json()["detail"]


def test_api_rejects_concurrent_inference_without_queueing(monkeypatch: pytest.MonkeyPatch) -> None:
    entered = threading.Event()
    release = threading.Event()

    class BlockingProvider:
        def diagnose(self, request: DiagnosticRequest):
            entered.set()
            release.wait(timeout=3)
            return valid_result()

        def close(self) -> None:
            pass

    monkeypatch.setattr(app_module, "OllamaProvider", BlockingProvider)
    responses: list[object] = []
    worker = threading.Thread(
        target=lambda: responses.append(
            api_client.post("/api/v1/model-diagnostics", json={"summary": "synthetic"})
        )
    )
    worker.start()
    assert entered.wait(timeout=2)
    rejected = api_client.post("/api/v1/model-diagnostics", json={"summary": "synthetic"})
    release.set()
    worker.join(timeout=4)
    assert rejected.status_code == 429
    assert len(responses) == 1 and responses[0].status_code == 200
