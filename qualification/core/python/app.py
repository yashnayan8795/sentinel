from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from provider import (
    DiagnosticRequest as ModelDiagnosticRequest,
    DiagnosticResponse as ModelDiagnosticResponse,
    OllamaProvider,
    ProviderMalformedResponse,
    ProviderTimeout,
    ProviderUnavailable,
)

app = FastAPI(title="SENTINEL M0.3 Python proof", version="1.0.0")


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
def diagnose(request: DiagnosticRequest) -> DiagnosticResponse:
    """Deterministic placeholder; no model or production reasoning is used."""
    return DiagnosticResponse(status="stubbed", summary=request.summary)


@app.post("/api/v1/model-diagnostics", response_model=ModelDiagnosticResponse)
def model_diagnose(request: ModelDiagnosticRequest) -> ModelDiagnosticResponse:
    provider = OllamaProvider()
    try:
        return provider.diagnose(request)
    except ProviderTimeout as exc:
        raise HTTPException(status_code=504, detail="model provider timed out") from exc
    except ProviderUnavailable as exc:
        raise HTTPException(status_code=503, detail="model provider unavailable") from exc
    except ProviderMalformedResponse as exc:
        raise HTTPException(status_code=502, detail="model provider returned invalid output") from exc
    finally:
        provider.close()
