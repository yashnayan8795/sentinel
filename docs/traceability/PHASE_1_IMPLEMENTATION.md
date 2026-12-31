# Phase 1 implementation and verification record

## Governance and entry

Implementation continues on `phase1/m1-control-plane-foundations` under the previously approved Phase 1 master directive. The exact owner-approved M0.1-B candidate and DOC-001 closure remain unchanged. The original full FR and exact NFR wording remain unrecovered. The owner-approved QF-03 deferral remains unchanged. The conditional Phase 0 acceptance already recorded in the [Phase 0 handover](PHASE_0_HANDOVER.md) satisfies M1.1 entry through bounded M0.3/QF-02 browser evidence; this record does not reopen that decision.

The qualification and review findings retain separate ownership. REV-004 remains resolved for its bounded Phase 0 PostgreSQL lifecycle; REV-011 through REV-013 remain resolved in their synthetic fixture scopes. Current production database and security evidence below does not retroactively broaden those findings or qualify Phase 2 capabilities.

## Repository boundaries

| Boundary | Current foundation | Limitation |
|---|---|---|
| Control Plane | `apps/control-plane/`: Java 21, Spring Boot modular monolith, versioned API, configuration validation, correlation IDs, health/readiness, sanitized errors, PostgreSQL/Flyway operations, OIDC resource server, scope enforcement and audit | No experiment plan, approval/grant lifecycle, fault action or Phase 2 registry |
| Intelligence Runtime | `apps/intelligence-runtime/`: Python 3.14, FastAPI, typed settings, diagnostics and deterministic provider/tool policy evaluation | No inference, retrieval, external provider call or tool execution |
| Workspace | `apps/workspace/`: React/TypeScript, OIDC authorization code with PKCE, session-scoped token storage, operation and authorized audit views | Production bundle excludes `apps/workspace/qualification/`; its separate qualification page uses the existing authenticated auditor session and cannot create grants or execute operations |
| Fault Executor | `apps/fault-executor/` boundary documentation | No executable adapter or action |
| Research Evaluator | `apps/research-evaluator/` boundary documentation | No dataset, label, evaluator asset or executable evaluation |
| Shared contracts | `contracts/openapi/`, `contracts/schemas/` | Contracts cover the bounded Phase 1 APIs only |
| Local infrastructure | `infrastructure/compose/`: PostgreSQL 17 with SCRAM and separate roles; optional loopback Keycloak 26.8.4 development profile | Keycloak `start-dev` is for local/CI verification, not production deployment |
| Qualification boundary | Existing repository `qualification/`, `scripts/qualification/`, and `apps/workspace/qualification/` remain separate from production entry points | Production modules and the production workspace entry do not import qualification fixture implementations |

## M1.1 — Production modular foundation

**Implementation:** Control Plane uses application, platform, intelligence, operations, and governance packages. Python uses independent `pyproject.toml`/`uv.lock`; the workspace uses pinned npm dependencies and a lockfile. The Java Maven wrapper is pinned. Liveness and readiness are available without model inference. The Python and Java runtime contracts use versioned APIs and sanitized errors. React operation views validate against the shared operation schema.

**Local verification:**

- `apps/control-plane`: `./mvnw -B test` passed 16 tests, with 8 PostgreSQL integration tests skipped when the explicit integration environment was absent. Scope and issuer/audience/expiry validator tests ran; the PostgreSQL cases were separately executed below.
- `apps/intelligence-runtime`: `uv run --locked python -m pytest -q` passed 6 tests. Two upstream deprecation warnings were emitted. `uv build` is included in CI.
- `apps/workspace`: `npm test` passed 9 tests; typecheck and production build passed; `npm audit --audit-level=moderate` reported zero vulnerabilities. The production bundle excludes the separate qualification page; the real Chromium journey exercises that page using an authenticated auditor session.
- Contract checks validate diagnostic, policy-decision and operation-view schemas from the shared `contracts/schemas/` files.

## M1.2 — Durable operations and PostgreSQL

**Implementation:** `V1__platform_operations.sql` defines operations, attempts, and audit base storage; V2 adds exact application/environment scope; V3 adds attributable audit fields and explicitly revokes runtime update/delete/truncate. The migrator and runtime roles are distinct. The runtime role cannot run schema DDL or mutate audit rows. Claims use `FOR UPDATE SKIP LOCKED`, leases, retry limits, and monotonic fencing tokens. Operation submission is idempotent across target and scope fields.

**Executed locally:** `scripts/phase1/test-postgres.ps1` used a unique Compose project, an ephemeral loopback port, and a disposable PostgreSQL 17 volume, with all host HBA rules verified as `scram-sha-256`. The full suite passed 16 tests: Java health/diagnostic tests, eight PostgreSQL integration cases, two scope cases, and two issuer/audience/expiry validator cases; zero failures, errors, or skips. The PostgreSQL cases cover migrations, runtime DDL denial, audit immutability, idempotency conflict, eight concurrent claims with one winner, stale fencing, bounded retry, terminal expired final lease, scope-before-pagination, runtime role, and persisted operation identity. The harness restarted PostgreSQL and the targeted persistence test passed with the same operation ID. Its uniquely named project, volume, and network were removed; the persistent developer database was not targeted.

The earlier first-run failures and fixes are recorded in the execution history: Windows supplied `Asia/Calcutta`, Flyway initially lacked Boot 4 auto-configuration and PostgreSQL module wiring, PostgreSQL 19 was unsupported by the selected Flyway version, a concurrency test had stale fixture rows, and the restart harness originally let test ordering delete its probe. The current pinned production proof uses PostgreSQL 17 and the corrected test harness.

## M1.3 — Identity, authorization, audit and policy

**Implemented:** Spring Security validates OIDC issuer, signature, expiry and required audience. It maps Keycloak realm roles and defaults all non-health routes to authentication. The shared authorization boundary requires exact `applicationId:environmentId` token scope pairs; operation reads are filtered and out-of-scope details return 404. Submit, read, denial and audit decisions use the authenticated token subject rather than a request-supplied actor. Audit storage is append-only to the runtime role and scoped audit reads require `sentinel-auditor`. The local/CI realm disables password grants, uses PKCE S256, and exposes only loopback ports. The runtime policy endpoint denies unconfigured providers, tools and scope pairs, and enforces explicit context-token, concurrency and deadline budgets without executing anything.

**Synthetic verification:** Maven scope tests passed exact-pair, cross-application, cross-environment and missing-claim denial. Validator tests passed valid issuer/audience plus wrong-issuer, wrong-audience and expired-claim denials. The PostgreSQL proof verified an attributable scoped audit record and runtime update denial across synthetic approval, expiry, abort and unknown-outcome records. Python tests verified default-deny provider/tool behavior and all configured budgets.

**Owner-reviewed and accepted for bounded M1.3 scope:** [GitHub Actions run 52913765860](https://github.com/yashnayan8795/sentinel/actions/runs/52913765860) passed the real Keycloak PKCE browser flow, exact single token exchange per callback, signed scope/role checks, operator/reader/auditor boundaries, self-scope mutation denial, logout and different-user login, frontend expiry and post-skew expired-token rejection, invalid credentials/signature, real browser-to-Java-to-Python diagnostic, malformed request, bounded downstream timeout and unavailability. Unit validation covers wrong issuer and audience. QF-05 is PASS for this scoped identity/access evidence. This does not qualify experiment grants or the full approval/audit lifecycle, which remain M3.1/M3.4 work.

## M1.4 — Authenticated workspace

**Implemented:** PKCE sign-in and sign-out, protected operation status, exact-scope display, role-gated operation submission, expiry handling independent of polling, ten-second bounded polling with abort cleanup, and an audit table gated by the server-side auditor role. The separate `apps/workspace/qualification/` page exposes a synthetic exact revision and reviewer-only fixture decision; it reads the current authenticated session, creates no grant, cannot execute operations, and is excluded from the production build. The only production state-changing workspace operation is a persisted platform health check.

**Owner-accepted for bounded M1.4 scope:** run 52913765860 passed exact submitted-operation terminal-state assertions, diagnostic bridge, cross-role and cross-scope denials, scoped audit, logout/session replacement, token expiry, and synthetic plan fixture revision/reviewer authorization assertions. M2.1 has not started.

## Resource limits

During the bounded local identity-profile check, Windows reported 16,832,090,112 bytes total physical RAM and 1,495,048,192 bytes free. Docker reported Keycloak at 544.2 MiB of its 1 GiB limit and PostgreSQL at 23.28 MiB of its 768 MiB limit. These are snapshots after Keycloak startup, not peak values and not a combined Java/Node/Chromium measurement. Because remaining host headroom was limited, the full authenticated browser stack is assigned to the GitHub-hosted Ubuntu runner. No model was loaded, no larger model was downloaded, no Kubernetes or live fault action ran, and no paid service was used.

## Requirements and acceptance status

| Requirement set | Phase 1 evidence | Current status |
|---|---|---|
| FR-41 | OIDC resource-server implementation, role mapping and exact scopes; owner-reviewed real browser evidence | IMPLEMENTED; bounded M1.3 scope accepted |
| FR-43 | Durable actor/scope/action/decision/correlation/outcome audit foundation; synthetic records and append-only test passed; experiment plan/grant linkage not implemented | PARTIAL; bounded foundation accepted; M3.1/M3.4 remains |
| FR-45 | Default-deny typed policy and budget tests; no provider or tool execution | PARTIAL; bounded policy foundation accepted; execution remains disabled |
| FR-49 | Authenticated operation workspace; separate synthetic fixture only, no experiment-grant workspace | PARTIAL; bounded M1.4 workspace accepted |
| NFR-01/02/15 | Independent builds, versioned contracts and test foundations | IMPLEMENTED; bounded M1.1 foundation accepted |
| NFR-04/14 | Durable operation/restart proof and correlation/error foundations; comprehensive observability/reconciliation remains later work | PARTIAL; M1.2 persistence slice accepted |
| NFR-06/08/17 | OIDC, scoped authorization and attributable append-only audit foundations | PARTIAL; bounded M1.3 evidence accepted; later lifecycle requirements remain |
| QF-02 | Phase 0 browser/core evidence | PASS for bounded M0.3 scope; not reopened |
| QF-03 | Real inference | NOT_TESTED; owner-approved conditional deferral remains active |
| QF-05 | Scoped identity/access | PASS for owner-reviewed bounded M1.3 evidence |
| QF-09 | Duplicate/restart/reconciliation safety | NOT_TESTED overall; owner-accepted M1.2 persistence slice; M3.4 reconciliation/lifecycle remains open |

The final authenticated-browser and PostgreSQL lifecycle evidence is recorded in [PR #4 remediation evidence](PR4_REMEDIATION.md). The owner accepts bounded M1.1–M1.4 implementation. QF-05 is PASS for the recorded identity/access evidence; QF-09 remains NOT_TESTED overall after acceptance of its M1.2 persistence slice. M3.4 reconciliation and full experiment lifecycle qualification remain open. QF-02 PASS, DOC-001 CLOSED, and the explicitly approved QF-03 conditional deferral remain unchanged.

The seven-phase, 30-primary-milestone roadmap and all 56 FR, 18 NFR, 134 decision identities, priority counts, qualification gates, and feasibility constraints remain unchanged. M1.1–M1.4 bounded foundations are owner-accepted. M2.1 has not started.
