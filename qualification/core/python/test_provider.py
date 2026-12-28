import json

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
