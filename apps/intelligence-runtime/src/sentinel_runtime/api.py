from typing import Literal
from uuid import UUID

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from sentinel_runtime.config import Settings, settings

app = FastAPI(title="SENTINEL Intelligence Runtime", version="1.0.0", docs_url=None, redoc_url=None)


class DiagnosticRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)
    api_version: Literal["v1"] = Field(default="v1", alias="apiVersion")
    summary: str = Field(min_length=1, max_length=settings.max_summary_characters)


class DiagnosticResponse(BaseModel):
    api_version: Literal["v1"] = Field(default="v1", serialization_alias="apiVersion")
    status: Literal["stubbed"]
    summary: str


class ErrorEnvelope(BaseModel):
    code: str
    message: str
    correlation_id: str = Field(serialization_alias="correlationId")


class PolicyRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)
    api_version: Literal["v1"] = Field(default="v1", alias="apiVersion")
    provider_id: str = Field(min_length=1, max_length=80, alias="providerId")
    tool_id: str = Field(min_length=1, max_length=80, alias="toolId")
    application_id: str = Field(pattern=r"^[a-z0-9][a-z0-9_-]{1,63}$", alias="applicationId")
    environment_id: str = Field(pattern=r"^[a-z0-9][a-z0-9_-]{1,63}$", alias="environmentId")
    context_tokens: int = Field(ge=1, alias="contextTokens")
    requested_concurrency: int = Field(ge=1, alias="requestedConcurrency")
    deadline_ms: int = Field(ge=1, alias="deadlineMs")


class PolicyDecision(BaseModel):
    api_version: Literal["v1"] = Field(default="v1", serialization_alias="apiVersion")
    allowed: bool
    reason_code: str = Field(serialization_alias="reasonCode")
    provider_id: str = Field(serialization_alias="providerId")
    tool_id: str = Field(serialization_alias="toolId")
    scope: str
    context_budget: int = Field(serialization_alias="contextBudget")
    concurrency_budget: int = Field(serialization_alias="concurrencyBudget")
    deadline_budget_ms: int = Field(serialization_alias="deadlineBudgetMs")


def evaluate_policy(request: PolicyRequest, policy: Settings = settings) -> PolicyDecision:
    scope = f"{request.application_id}:{request.environment_id}"
    if request.provider_id not in policy.authorized_providers:
        reason = "PROVIDER_NOT_AUTHORIZED"
    elif request.tool_id not in policy.authorized_tools:
        reason = "TOOL_NOT_AUTHORIZED"
    elif scope not in policy.authorized_scopes:
        reason = "SCOPE_NOT_AUTHORIZED"
    elif request.context_tokens > policy.max_context_tokens:
        reason = "CONTEXT_BUDGET_EXCEEDED"
    elif request.requested_concurrency > policy.max_concurrency:
        reason = "CONCURRENCY_BUDGET_EXCEEDED"
    elif request.deadline_ms > policy.max_deadline_ms:
        reason = "DEADLINE_BUDGET_EXCEEDED"
    else:
        reason = "AUTHORIZED"
    return PolicyDecision(
        allowed=reason == "AUTHORIZED", reason_code=reason,
        provider_id=request.provider_id, tool_id=request.tool_id, scope=scope,
        context_budget=policy.max_context_tokens,
        concurrency_budget=policy.max_concurrency,
        deadline_budget_ms=policy.max_deadline_ms,
    )


@app.middleware("http")
async def correlation_header(request: Request, call_next):
    supplied = request.headers.get("X-Correlation-ID", "")
    try:
        correlation_id = str(UUID(supplied))
    except (ValueError, AttributeError):
        correlation_id = str(UUID(int=__import__("secrets").randbits(128), version=4))
    request.state.correlation_id = correlation_id
    response = await call_next(request)
    response.headers["X-Correlation-ID"] = correlation_id
    return response


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, _: RequestValidationError):
    body = ErrorEnvelope(
        code="INVALID_REQUEST",
        message="The request is invalid.",
        correlation_id=request.state.correlation_id,
    )
    return JSONResponse(status_code=400, content=body.model_dump(by_alias=True))


@app.get("/health/live", response_model=dict[str, str])
def liveness() -> dict[str, str]:
    return {"status": "UP", "version": "v1"}


@app.get("/health/ready", response_model=dict[str, str])
def readiness() -> dict[str, str]:
    return {"status": "UP", "version": "v1"}


@app.post("/api/v1/diagnostics", response_model=DiagnosticResponse)
def diagnose(body: DiagnosticRequest) -> DiagnosticResponse:
    """Deterministic contract fixture; model inference is never enabled implicitly."""
    return DiagnosticResponse(status="stubbed", summary=body.summary)


@app.post("/api/v1/policy/evaluate", response_model=PolicyDecision)
def policy_evaluate(body: PolicyRequest) -> PolicyDecision:
    """Pure policy decision only; this endpoint never invokes providers or tools."""
    return evaluate_policy(body)
