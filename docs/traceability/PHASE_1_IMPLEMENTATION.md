# Phase 1 implementation and verification record

## Governance and entry

Implementation continues on `phase1/m1-control-plane-foundations` under the previously approved Phase 1 master directive. The exact owner-approved M0.1-B candidate and DOC-001 closure remain unchanged. The original full FR and exact NFR wording remain unrecovered. The owner-approved QF-03 deferral remains unchanged. The conditional Phase 0 acceptance already recorded in the [Phase 0 handover](PHASE_0_HANDOVER.md) satisfies M1.1 entry through bounded M0.3/QF-02 browser evidence; this record does not reopen that decision.

The qualification and review findings retain separate ownership. REV-004 remains resolved for its bounded Phase 0 PostgreSQL lifecycle; REV-011 through REV-013 remain resolved in their synthetic fixture scopes. Current production database and security evidence below does not retroactively broaden those findings or qualify Phase 2 capabilities.

## Repository boundaries

| Boundary | Current foundation | Limitation |
|---|---|---|
| Control Plane | `apps/control-plane/`: Java 21, Spring Boot modular monolith, versioned API, configuration validation, correlation IDs, health/readiness, sanitized errors, PostgreSQL/Flyway operations, OIDC resource server, scope enforcement and audit | No experiment plan, approval/grant lifecycle, fault action or Phase 2 registry |
| Intelligence Runtime | `apps/intelligence-runtime/`: Python 3.14, FastAPI, typed settings, diagnostics and deterministic provider/tool policy evaluation | No inference, retrieval, external provider call or tool execution |
| Workspace | `apps/workspace/`: React/TypeScript, OIDC authorization code with PKCE, session-scoped token storage, operation and authorized audit views | No experiment plan or grant UI; real authenticated Chromium result awaits the current Actions run |
| Fault Executor | `apps/fault-executor/` boundary documentation | No executable adapter or action |
| Research Evaluator | `apps/research-evaluator/` boundary documentation | No dataset, label, evaluator asset or executable evaluation |
| Shared contracts | `contracts/openapi/`, `contracts/schemas/` | Contracts cover the bounded Phase 1 APIs only |
| Local infrastructure | `infrastructure/compose/`: PostgreSQL 17 with SCRAM and separate roles; optional loopback Keycloak 26.8.4 development profile | Keycloak `start-dev` is for local/CI verification, not production deployment |
| Qualification boundary | Existing `qualification/` and `scripts/qualification/` remain separate | Production packages do not import qualification fixture modules |

## M1.1 — Production modular foundation

**Implementation:** Control Plane uses application, platform, intelligence, operations, and governance packages. Python uses independent `pyproject.toml`/`uv.lock`; the workspace uses pinned npm dependencies and a lockfile. The Java Maven wrapper is pinned. Liveness and readiness are available without model inference. The Python and Java runtime contracts use versioned APIs and sanitized errors. React operation views validate against the shared operation schema.

**Local verification:**

- `apps/control-plane`: `./mvnw -B test` passed 13 tests total, 7 passed and 6 PostgreSQL integration cases skipped when the explicit integration environment was absent. Scope and issuer/audience/expiry validator tests ran; the skipped PostgreSQL cases were separately executed below.
- `apps/intelligence-runtime`: `uv run --locked python -m pytest -q` passed 6 tests. Two upstream deprecation warnings were emitted. `uv build` is included in CI.
- `apps/workspace`: `npm test` passed 5 tests; typecheck and production build passed; `npm audit --audit-level=moderate` reported zero vulnerabilities.
- Contract checks validate diagnostic, policy-decision and operation-view schemas from the shared `contracts/schemas/` files.

## M1.2 — Durable operations and PostgreSQL

**Implementation:** `V1__platform_operations.sql` defines operations, attempts, and audit base storage; V2 adds exact application/environment scope; V3 adds attributable audit fields and explicitly revokes runtime update/delete/truncate. The migrator and runtime roles are distinct. The runtime role cannot run schema DDL or mutate audit rows. Claims use `FOR UPDATE SKIP LOCKED`, leases, retry limits, and monotonic fencing tokens. Operation submission is idempotent across target and scope fields.

**Executed locally:** `scripts/phase1/test-postgres.ps1` used the owned Compose PostgreSQL 17 container, with all host HBA rules verified as `scram-sha-256`, and ran Maven with `SENTINEL_RUN_POSTGRES_INTEGRATION=1`. The full suite passed 13 tests: Java health/diagnostic tests, six PostgreSQL integration cases, two scope cases, and one issuer/audience/expiry validator case; zero failures, errors, or skips. The integration cases covered migrations, runtime DDL denial, audit immutability, idempotency conflict, eight concurrent claims with one winner, stale fencing, bounded retry, runtime role, and persisted operation identity. The harness then restarted PostgreSQL and the targeted persistence test passed with the same operation ID. The test harness does not remove the local named volume.

The earlier first-run failures and fixes are recorded in the execution history: Windows supplied `Asia/Calcutta`, Flyway initially lacked Boot 4 auto-configuration and PostgreSQL module wiring, PostgreSQL 19 was unsupported by the selected Flyway version, a concurrency test had stale fixture rows, and the restart harness originally let test ordering delete its probe. The current pinned production proof uses PostgreSQL 17 and the corrected test harness.

## M1.3 — Identity, authorization, audit and policy

**Implemented:** Spring Security validates OIDC issuer, signature, expiry and required audience. It maps Keycloak realm roles and defaults all non-health routes to authentication. The shared authorization boundary requires exact `applicationId:environmentId` token scope pairs; operation reads are filtered and out-of-scope details return 404. Submit, read, denial and audit decisions use the authenticated token subject rather than a request-supplied actor. Audit storage is append-only to the runtime role and scoped audit reads require `sentinel-auditor`. The local/CI realm disables password grants, uses PKCE S256, and exposes only loopback ports. The runtime policy endpoint denies unconfigured providers, tools and scope pairs, and enforces explicit context-token, concurrency and deadline budgets without executing anything.

**Synthetic verification:** Maven scope tests passed exact-pair, cross-application, cross-environment and missing-claim denial. Validator tests passed valid issuer/audience plus wrong-issuer, wrong-audience and expired-claim denials. The PostgreSQL proof verified an attributable scoped audit record and runtime update denial across synthetic approval, expiry, abort and unknown-outcome records. Python tests verified default-deny provider/tool behavior and all configured budgets.

**Still required:** real Keycloak browser authentication, the browser-to-Java-to-Python diagnostic path, invalid-request handling, HTTP 401/403, role denial, cross-scope detail denial, logout, and token expiry are exercised by the `authenticated-browser` GitHub Actions job. Java diagnostic integration tests separately cover malformed upstream responses, runtime unavailability, and bounded timeout. QF-05 remains NOT_TESTED until real OIDC evidence and its acceptance disposition are recorded. FR-41/FR-43/FR-45 remain in progress; full future experiment grant/audit lifecycle remains M3.1/M3.4 work.

## M1.4 — Authenticated workspace

**Implemented:** PKCE sign-in and sign-out, protected operation status, exact-scope display, role-gated operation submission, 401 session handling, 403 denial handling, ten-second bounded polling with abort cleanup, and an audit table gated by the server-side auditor role. The only state-changing workspace operation is a persisted platform health check; no experiment plan or approval authority is present.

**Still required:** authenticated Chromium journey and the real persisted-operation, diagnostic bridge, cross-role, cross-scope, audit, logout and expiry assertions in GitHub Actions. FR-49's experiment-plan fixture/revision approval UI is not implemented; this workspace currently covers the Phase 1 authenticated operations foundation only. M1.4 is not yet verified or accepted.

## Resource limits

During the bounded local identity-profile check, Windows reported 16,832,090,112 bytes total physical RAM and 1,495,048,192 bytes free. Docker reported Keycloak at 544.2 MiB of its 1 GiB limit and PostgreSQL at 23.28 MiB of its 768 MiB limit. These are snapshots after Keycloak startup, not peak values and not a combined Java/Node/Chromium measurement. Because remaining host headroom was limited, the full authenticated browser stack is assigned to the GitHub-hosted Ubuntu runner. No model was loaded, no larger model was downloaded, no Kubernetes or live fault action ran, and no paid service was used.

## Requirements and acceptance status

| Requirement set | Phase 1 evidence | Current status |
|---|---|---|
| FR-41 | OIDC resource-server implementation, role mapping and exact scopes; real browser evidence pending | IN_PROGRESS |
| FR-43 | Durable actor/scope/action/decision/correlation/outcome audit foundation; synthetic records and append-only test passed; experiment plan/grant linkage not implemented | IN_PROGRESS |
| FR-45 | Default-deny typed policy and budget tests; no provider or tool execution | IN_PROGRESS |
| FR-49 | Authenticated operation workspace and browser suite implementation; no experiment-plan approval workspace | IN_PROGRESS |
| NFR-01/02/15 | Independent builds, versioned contracts and test foundations | IMPLEMENTED; milestone review pending |
| NFR-04/14 | Durable operation/restart proof and correlation/error foundations; comprehensive observability/reconciliation remains later work | PARTIAL |
| NFR-06/08/17 | OIDC, scoped authorization and attributable append-only audit foundations | IN_PROGRESS; real OIDC CI and owner review pending |
| QF-02 | Phase 0 browser/core evidence | PASS for bounded M0.3 scope; not reopened |
| QF-03 | Real inference | NOT_TESTED; owner-approved conditional deferral remains active |
| QF-05/QF-09 | Identity and durable-operation evidence | Executed evidence recorded; qualification gate acceptance remains pending |

The seven-phase, 30-primary-milestone roadmap and all 56 FR, 18 NFR, 134 decision identities, priority counts, qualification gates, and feasibility constraints remain unchanged. M2.1 has not started. M1.1–M1.4 acceptance decisions remain reserved for the project owner.
