# Intelligence Runtime

Python 3.14 and FastAPI service with typed Pydantic settings and versioned `/api/v1/diagnostics`. Startup and health do not require Ollama or model weights. The current deterministic response is a contract implementation only; it is not inference or an investigation feature.

```powershell
uv sync --locked
uv run uvicorn sentinel_runtime.api:app --app-dir src --host 127.0.0.1 --port 8081
uv run pytest
```
