import json
from pathlib import Path

import fastjsonschema
from fastapi.testclient import TestClient

from sentinel_runtime.api import PolicyRequest, app, evaluate_policy
from sentinel_runtime.config import Settings

client = TestClient(app)


def test_health_and_diagnostic_contract():
    assert client.get("/health/live").json() == {"status": "UP", "version": "v1"}
    response = client.post(
        "/api/v1/diagnostics",
        json={"api_version": "v1", "summary": "synthetic contract probe"},
        headers={"X-Correlation-ID": "49947249-1ca1-4db7-a00d-acec9c747945"},
    )
    assert response.status_code == 200
    assert response.json() == {"apiVersion": "v1", "status": "stubbed", "summary": "synthetic contract probe"}
    assert response.headers["X-Correlation-ID"] == "49947249-1ca1-4db7-a00d-acec9c747945"


def test_invalid_contract_is_bounded_and_sanitized():
    response = client.post("/api/v1/diagnostics", json={"summary": "x" * 201, "extra": "discard"})
    assert response.status_code == 400
    assert response.json()["code"] == "INVALID_REQUEST"
    assert "input" not in response.text.lower()


def test_readiness_is_separate_from_model_inference():
    assert client.get("/health/ready").json() == {"status": "UP", "version": "v1"}


def test_response_matches_authoritative_shared_schema():
    schema_path = Path(__file__).parents[3] / "contracts" / "schemas" / "diagnostic-response-v1.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    response = client.post("/api/v1/diagnostics", json={"summary": "contract-check"})
    fastjsonschema.compile(schema)(response.json())


def test_provider_tool_scope_and_budget_policy_is_default_deny_and_bounded():
    request = PolicyRequest(
        providerId="synthetic-provider", toolId="read-summary", applicationId="test-app",
        environmentId="test-env", contextTokens=1000, requestedConcurrency=1, deadlineMs=1000,
    )
    denied = evaluate_policy(request, Settings())
    assert denied.allowed is False
    assert denied.reason_code == "PROVIDER_NOT_AUTHORIZED"

    authorized_policy = Settings(
        authorized_providers=frozenset({"synthetic-provider"}),
        authorized_tools=frozenset({"read-summary"}),
        authorized_scopes=frozenset({"test-app:test-env"}),
    )
    assert evaluate_policy(request, authorized_policy).allowed is True
    assert evaluate_policy(request.model_copy(update={"context_tokens": 2049}), authorized_policy).reason_code == "CONTEXT_BUDGET_EXCEEDED"
    assert evaluate_policy(request.model_copy(update={"requested_concurrency": 2}), authorized_policy).reason_code == "CONCURRENCY_BUDGET_EXCEEDED"
    assert evaluate_policy(request.model_copy(update={"deadline_ms": 3001}), authorized_policy).reason_code == "DEADLINE_BUDGET_EXCEEDED"


def test_policy_endpoint_does_not_authorize_unconfigured_provider_or_tool():
    response = client.post("/api/v1/policy/evaluate", json={
        "providerId": "unapproved", "toolId": "shell", "applicationId": "test-app",
        "environmentId": "test-env", "contextTokens": 1, "requestedConcurrency": 1, "deadlineMs": 100,
    })
    assert response.status_code == 200
    assert response.json()["allowed"] is False
    assert response.json()["reasonCode"] == "PROVIDER_NOT_AUTHORIZED"
    schema_path = Path(__file__).parents[3] / "contracts" / "schemas" / "policy-decision-v1.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    fastjsonschema.compile(schema)(response.json())
