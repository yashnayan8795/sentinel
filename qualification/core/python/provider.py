"""Bounded Ollama provider adapter used by the M0.3 qualification proof."""

from __future__ import annotations

import json
import os
from typing import Annotated, Literal

import httpx
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator


class DiagnosticRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    summary: str = Field(min_length=1, max_length=400)
    evidence: list[str] = Field(default_factory=list, max_length=6)

    @field_validator("evidence")
    @classmethod
    def validate_evidence_items(cls, values: list[str]) -> list[str]:
        if any(not item.strip() for item in values):
            raise ValueError("evidence items must not be blank")
        if any(len(item) > 512 for item in values):
            raise ValueError("each evidence item is limited to 512 characters")
        return values

    @model_validator(mode="after")
    def validate_total_budget(self) -> "DiagnosticRequest":
        if sum(len(item) for item in self.evidence) > 2048:
            raise ValueError("total evidence is limited to 2048 characters")
        return self


class Finding(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    category: Literal["observation", "hypothesis", "unknown"]
    statement: str = Field(min_length=1, max_length=300)
    evidence_indices: list[int] = Field(default_factory=list, max_length=6)

    @field_validator("statement")
    @classmethod
    def statement_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("statement must not be blank")
        return value


class DiagnosticResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    status: Literal["complete"]
    findings: list[Finding] = Field(min_length=1, max_length=5)
    limitations: Annotated[str, Field(min_length=1, max_length=300)]

    @field_validator("limitations")
    @classmethod
    def limitations_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("limitations must not be blank")
        return value

    @model_validator(mode="after")
    def observations_require_evidence(self) -> "DiagnosticResponse":
        if any(f.category == "observation" and not f.evidence_indices for f in self.findings):
            raise ValueError("observations must reference evidence")
        return self


OUTPUT_SCHEMA = DiagnosticResponse.model_json_schema()
SYSTEM_PROMPT = (
    "Analyze only the supplied synthetic diagnostic data. Separate observations, "
    "hypotheses, and unknowns. Do not claim causality without evidence. Return JSON "
    "matching the supplied schema. Evidence indices are zero-based indices into evidence."
)


class ProviderUnavailable(Exception):
    pass


class ProviderTimeout(Exception):
    pass


class ProviderMalformedResponse(Exception):
    pass


class OllamaProvider:
    def __init__(
        self,
        *,
        base_url: str | None = None,
        model: str | None = None,
        timeout_seconds: float = 25.0,
        client: httpx.Client | None = None,
    ) -> None:
        if not 0.1 <= timeout_seconds <= 60:
            raise ValueError("timeout_seconds must be in [0.1, 60]")
        self.base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")).rstrip("/")
        self.model = model or os.getenv("OLLAMA_MODEL", "qwen3:4b")
        self.timeout_seconds = timeout_seconds
        self._client = client or httpx.Client(timeout=httpx.Timeout(timeout_seconds))
        self._owns_client = client is None

    def diagnose(self, request: DiagnosticRequest) -> DiagnosticResponse:
        try:
            response = self._client.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model,
                    "stream": False,
                    "keep_alive": 0,
                    "format": OUTPUT_SCHEMA,
                    "options": {"num_ctx": 2048, "num_predict": 256, "temperature": 0},
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": request.model_dump_json()},
                    ],
                },
                timeout=self.timeout_seconds,
            )
            response.raise_for_status()
        except httpx.TimeoutException as exc:
            raise ProviderTimeout("model provider timed out") from exc
        except httpx.HTTPError as exc:
            raise ProviderUnavailable("model provider unavailable") from exc

        try:
            envelope = response.json()
            content = envelope["message"]["content"]
            parsed = json.loads(content) if isinstance(content, str) else content
            result = DiagnosticResponse.model_validate(parsed)
            for finding in result.findings:
                if any(index >= len(request.evidence) or index < 0 for index in finding.evidence_indices):
                    raise ValueError("evidence index out of range")
            return result
        except (ValueError, TypeError, KeyError, ValidationError) as exc:
            raise ProviderMalformedResponse("model provider returned invalid structured output") from exc

    def close(self) -> None:
        if self._owns_client:
            self._client.close()
