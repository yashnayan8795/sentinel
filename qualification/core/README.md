# M0.3 core technology qualification proofs

These disposable qualification applications demonstrate technology behavior only. They do not implement SENTINEL production domains. Test data is synthetic.

## Scope and current limits

- Java 21 / Spring Boot: health, versioned JSON API, request validation, positive and negative tests.
- Python / FastAPI / Pydantic: health, diagnostic placeholder, validation, positive and negative tests.
- React / TypeScript: local status UI, API loading/success/error states, type check and production build.
- PostgreSQL/Flyway, cross-runtime path, and Ollama remain separate M0.3 work packages. PostgreSQL currently needs an accessible Docker engine. No live executor is included.

Each runtime's exact commands and results are recorded in `docs/qualification/M0.3_CORE_PROOFS.md`. Runtime virtual environments, node_modules, and build output are ignored in this directory.

# Qualification proof boundary

This directory contains disposable M0.3 engineering and qualification proofs. It is not a production module. Keep its tests, dependency manifests/locks, Maven wrapper, and migration scripts with the evidence they support.

Future production modules must not import, package, or depend on code in `qualification/core/` or `qualification/feasibility/`. Production implementations require their own reviewed module boundaries, contracts, configuration, and tests. Qualification fixtures can inform test cases but are not production adapters or services.
