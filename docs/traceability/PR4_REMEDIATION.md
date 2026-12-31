# PR #4 authentication and lifecycle remediation evidence

This record tracks implementation and verification associated with PR #4. The owner accepts the bounded M1.1–M1.4 foundations and reviewed the QF-05 and M1.2 QF-09 evidence. The full QF-09 gate is not passed: M3.4 reconciliation and experiment lifecycle criteria remain open. DOC-001 closure, QF-02 acceptance, and the owner-approved conditional QF-03 deferral are unchanged.

## Authentication failure

The prior authenticated-browser run (52812563472) completed provisioning and all service readiness steps, then reported HTTP 400 responses from the Keycloak token endpoint on four callback attempts. React logged only `ErrorResponse`; the previous instrumentation did not capture the OAuth error code, so the exact server error for those historical responses is unavailable. The browser failed at the first authenticated-state assertion, while PostgreSQL and the other CI jobs passed.

The callback was processed from a React mount effect while React StrictMode was enabled, which permits the effect to run twice in development. The remediation adds a shared single-flight callback promise, effect lifecycle guards, URL cleanup, and regression coverage. On the final real browser run, every authorization callback made exactly one successful token exchange; all seven journeys passed. This confirms the callback fix. Keycloak provisioning now manages the scope attribute before creating identities and declares a multivalued String claim. Browser diagnostics capture only allowlisted OAuth error identifiers if a token request fails; secrets and response bodies are excluded. The old token endpoint error code was not logged by the previous workflow and cannot be reconstructed from its retained logs.

## Review findings

| Finding | Remediation | Evidence state |
|---|---|---|
| REV-014 | Integration tests use a unique Compose project, ephemeral loopback host port, and isolated disposable volume; cleanup removes only those resources. | Verified locally and in the final PostgreSQL lifecycle job. |
| REV-015 | Expired final-attempt leases transition to terminal FAILED with the attempt recorded UNKNOWN. | PostgreSQL regression passed locally and in the final PostgreSQL lifecycle job. |
| REV-016 | Removed the permit-all test chain from production sources; test-only authorization configuration is under test sources and imported by the relevant tests. | Maven and final Java CI passed; production source inspection confirms no test chain. |
| REV-017 | Operation list scope predicates are applied in SQL before ordering and LIMIT. | Scoped pagination regression passed locally and in the final PostgreSQL lifecycle job. |
| REV-018 | The harmless platform-check worker is enabled explicitly in browser CI and reaches SUCCEEDED; persistence, lease recovery, terminal completion, and restart identity are covered by PostgreSQL tests. | Final authenticated-browser and PostgreSQL lifecycle jobs passed. |
| REV-019 | Isolated the synthetic plan fixture under `apps/workspace/qualification/`, outside the production workspace entry/bundle. It uses the current authenticated auditor session, presents exact plan revisions, and invalidates an old fixture decision after edits. It cannot create a grant or execute work. | Final authenticated-browser fixture and role assertions passed; production build excludes the fixture entry. |

## Executed checks

- Workspace: Vitest 9 passed; TypeScript typecheck and production build passed; npm audit reported zero vulnerabilities.
- Control Plane default suite: 16 passed, 8 PostgreSQL integration tests skipped because the explicit integration flag was absent.
- Isolated PostgreSQL harness: 16 passed, zero skipped; all 8 PostgreSQL integration cases ran. A separate post-restart probe returned the same operation identity. The unique integration volume and network were removed.
- Playwright test discovery found the authenticated browser cases. Discovery is not counted as browser execution.
- GitHub Actions [run 52913765860](https://github.com/yashnayan8795/sentinel/actions/runs/52913765860) passed all five jobs on the prior code head: Java Control Plane, Python Runtime, Workspace, PostgreSQL lifecycle, and authenticated browser. The Chromium journey passed 7/7 tests, including successful single-exchange PKCE logins, exact signed scope/role claims, operator/reader/auditor access, user self-scope edit denial, logout and different-user login, session expiry with post-skew server rejection, invalid credentials/signature, qualification-only plan revision/reviewer controls, exact submitted operation ID reaching SUCCEEDED, real browser-to-Java-to-Python success, bounded downstream timeout, and downstream unavailability. PostgreSQL tests and the explicit restart identity probe passed. The final closeout head reruns the affected E2E and all other workflow jobs.
- Runner snapshot after browser execution: 16,759,283,712 bytes RAM total, 14,277,234,688 bytes available; swap 3,221,221,376 bytes total with zero used; filesystem 88,662,294,528 bytes available. Keycloak used 566.1 MiB of its 1 GiB limit; PostgreSQL used 37.62 MiB of its 768 MiB limit. Process RSS at snapshot: Java 600,868/344,968/237,208 KiB and Python 30,940/37,024 KiB. This is a post-test snapshot, not peak consumption; no workload or model inference capacity is inferred.

Owner disposition: QF-05 PASS for the bounded M1.3 scoped identity/access evidence. The M1.2 persistence slice of QF-09 is accepted for idempotency, restart persistence, concurrency/fencing, bounded retry and terminal operation status; QF-09 remains NOT_TESTED overall until M3.4 reconciliation, uncertain outcomes and complete experiment lifecycle/cleanup criteria pass. M1.1–M1.4 are accepted for bounded foundations only. No experiment grant authority, real model inference, live fault execution or Phase 2 capability is accepted. DOC-001, QF-02, and QF-03 owner dispositions remain unchanged.
