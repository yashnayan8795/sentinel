from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from threading import BoundedSemaphore
import os
import time
from fastapi.responses import Response

from provider import (
    DiagnosticRequest as ModelDiagnosticRequest,
    DiagnosticResponse as ModelDiagnosticResponse,
    OllamaProvider,
    ProviderMalformedResponse,
    ProviderTimeout,
    ProviderUnavailable,
)

app = FastAPI(title="SENTINEL M0.3 Python proof", version="1.0.0")
_inference_gate = BoundedSemaphore(value=1)


class DiagnosticRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    summary: str = Field(min_length=1, max_length=200)


class DiagnosticResponse(BaseModel):
    status: str
    summary: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "UP"}


@app.post("/api/v1/diagnostics", response_model=DiagnosticResponse)
def diagnose(request: DiagnosticRequest) -> DiagnosticResponse | Response:
    """Deterministic placeholder; no model or production reasoning is used."""
    if os.getenv("SENTINEL_E2E_FAILURE_CASES") == "1":
        if request.summary == "synthetic browser integration check":
            time.sleep(1.2)
        if request.summary == "__e2e_unavailable__":
            raise HTTPException(status_code=503, detail="synthetic downstream unavailable")
        if request.summary == "__e2e_malformed__":
            return Response(content='{"status":false}', media_type="application/json")
        if request.summary == "__e2e_timeout__":
            time.sleep(3)
    return DiagnosticResponse(status="stubbed", summary=request.summary)


@app.post("/api/v1/model-diagnostics", response_model=ModelDiagnosticResponse)
def model_diagnose(request: ModelDiagnosticRequest) -> ModelDiagnosticResponse:
    if not _inference_gate.acquire(blocking=False):
        raise HTTPException(status_code=429, detail="model inference capacity is busy")
    provider: OllamaProvider | None = None
    try:
        provider = OllamaProvider()
        return provider.diagnose(request)
    except ProviderTimeout as exc:
        raise HTTPException(status_code=504, detail="model provider timed out") from exc
    except ProviderUnavailable as exc:
        raise HTTPException(status_code=503, detail="model provider unavailable") from exc
    except ProviderMalformedResponse as exc:
        raise HTTPException(status_code=502, detail="model provider returned invalid output") from exc
    finally:
        try:
            if provider is not None:
                provider.close()
        finally:
            _inference_gate.release()
