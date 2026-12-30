# SENTINEL development

The production-oriented Phase 1 modules live under `apps/`; qualification proofs remain under `qualification/` and are not imported by production code. Java, Python, and the workspace build independently. PostgreSQL and the local Keycloak development realm are optional local infrastructure with loopback-only ports.

## Prerequisites

- Java 21
- Python 3.14 and `uv` 0.9.18
- Node.js 24 and npm
- Docker Engine with Compose v2

Copy `infrastructure/compose/.env.example` to `infrastructure/compose/.env`, then replace the database and Keycloak placeholder passwords with unique local values. `.env` is ignored by Git. Keycloak runs its development mode only in this local Compose profile; production deployment settings require a separate reviewed configuration.

## Start local infrastructure

```powershell
docker compose --env-file infrastructure/compose/.env -f infrastructure/compose/compose.yaml --profile identity up -d --wait
```

PostgreSQL listens at `127.0.0.1:15432`; Keycloak listens at `127.0.0.1:8180`. PostgreSQL host connections require SCRAM-SHA-256. Flyway uses `sentinel_migrator`; application requests use `sentinel_runtime`. The database volume is named and project-owned.

The imported realm is `sentinel`. Create local users through the Keycloak admin console at `http://127.0.0.1:8180/`, assign one of `sentinel-reader`, `sentinel-operator`, or `sentinel-auditor`, and set the user attribute `sentinel_scopes` to a JSON array of exact `application-id:environment-id` pairs (for example `local-app:local-dev`). The browser client is public and requires authorization code with PKCE S256. Direct password grants are disabled.

## Start the services

Load the relevant process-only values from the ignored `.env` in PowerShell:

```powershell
$localValues = @{}
Get-Content infrastructure/compose/.env | ForEach-Object {
  if ($_ -match '^([A-Z0-9_]+)=(.*)$') { $localValues[$Matches[1]] = $Matches[2] }
}
$env:SENTINEL_DB_URL = 'jdbc:postgresql://127.0.0.1:15432/sentinel'
$env:SENTINEL_DB_USER = 'sentinel_runtime'
$env:SENTINEL_DB_PASSWORD = $localValues['SENTINEL_RUNTIME_PASSWORD']
$env:SENTINEL_MIGRATION_DB_USER = 'sentinel_migrator'
$env:SENTINEL_MIGRATION_DB_PASSWORD = $localValues['SENTINEL_MIGRATION_PASSWORD']
$env:SENTINEL_OIDC_ISSUER = 'http://127.0.0.1:8180/realms/sentinel'
$env:SENTINEL_OIDC_AUDIENCE = 'sentinel-control-plane'
```

Start each service in its own terminal:

```powershell
cd apps/intelligence-runtime
uv sync --locked
uv run uvicorn sentinel_runtime.api:app --host 127.0.0.1 --port 8081
```

```powershell
cd apps/control-plane
$env:JAVA_TOOL_OPTIONS = '-Duser.timezone=UTC'
.\mvnw.cmd spring-boot:run
```

```powershell
cd apps/workspace
npm ci
$env:VITE_OIDC_AUTHORITY = 'http://127.0.0.1:8180/realms/sentinel'
npm run dev
```

The workspace is at `http://127.0.0.1:5173`. Its API requests pass through the Vite proxy to the Control Plane. Model inference, provider execution, tool execution, and fault execution remain unavailable.

## Verification

```powershell
cd apps/control-plane
.\mvnw.cmd -B test
```

```powershell
cd apps/intelligence-runtime
uv sync --locked
uv run python -m pytest -q
uv build
```

```powershell
cd apps/workspace
npm ci
npm test
npm run typecheck
npm run build
npm audit --audit-level=moderate
npm run test:e2e
```

`npm run test:e2e` requires the actual services, imported Keycloak realm, and the four test identities used by the CI workflow. It never mocks browser-to-backend traffic. The GitHub Actions `authenticated-browser` job provisions isolated users and containers, measures resource use, and tears down its resources.

Run the real local PostgreSQL lifecycle and restart proof with:

```powershell
cd D:\SENTINEL
.\scripts\phase1\test-postgres.ps1
```

The script uses the named `sentinel-dev_sentinel-postgres17-data` volume and restarts only the owned `postgres` service. It keeps the local database volume after the test. Use `docker compose --env-file infrastructure/compose/.env -f infrastructure/compose/compose.yaml --profile identity down` to stop local infrastructure while preserving data. Add `-v` only when intentionally removing the owned local database volume.

## Configuration boundary

The runtime policy interface denies unconfigured provider identities, tools, and scope pairs by default. Optional comma-free JSON arrays are configured with `SENTINEL_RUNTIME_AUTHORIZED_PROVIDERS`, `SENTINEL_RUNTIME_AUTHORIZED_TOOLS`, and `SENTINEL_RUNTIME_AUTHORIZED_SCOPES`; budgets use `SENTINEL_RUNTIME_MAX_CONTEXT_TOKENS`, `SENTINEL_RUNTIME_MAX_CONCURRENCY`, and `SENTINEL_RUNTIME_MAX_DEADLINE_MS`. A policy response is a decision only and does not invoke a provider or tool. Do not put model weights, raw telemetry, credentials, evaluator labels, or protected datasets in the repository.
