# M0.3 core technology qualification proofs

These disposable qualification applications demonstrate technology behavior only. They do not implement SENTINEL production domains. Test data is synthetic.

## Scope and current limits

- Java 21 / Spring Boot: health, versioned JSON API, request validation, positive and negative tests.
- Python / FastAPI / Pydantic: health, diagnostic placeholder, validation, positive and negative tests.
- React / TypeScript: local status UI, API loading/success/error states, type check and production build.
- PostgreSQL/Flyway, cross-runtime path, and Ollama remain separate M0.3 work packages. PostgreSQL currently needs an accessible Docker engine. No live executor is included.

Each runtime's exact commands and results are recorded in `docs/qualification/M0.3_CORE_PROOFS.md`. Runtime virtual environments, node_modules, and build output are ignored in this directory.
