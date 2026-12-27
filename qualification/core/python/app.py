from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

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
