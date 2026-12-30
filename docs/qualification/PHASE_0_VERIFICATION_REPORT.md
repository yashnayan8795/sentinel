# Phase 0 consolidated verification report (review candidate)

## Scope and disposition

This report consolidates available Phase 0 implementation and proof evidence from the merged PR #1 baseline. The owner has approved the delivered M0 engineering checkpoint and accepted the PR #1 merge. This is not a claim that unexecuted technical tests passed, does not accept an exact changed M0.1-B catalogue hash, and does not promote any QF gate. DOC-001 source provenance remains open; QF-01 through QF-12 remain `NOT_TESTED`.

## Verified evidence

- M0.1 catalogue: 56 FR, 18 NFR, preserved identities and priorities; candidate, product, and matrix binding fields were compared. Original full FR wording and exact NFR source wording remain unavailable.
- M0.2: Windows PowerShell 5.1; Ollama 0.40.26/API; Helm 4.3.3; kubectl 1.34.1; Kustomize 5.7.1. No Kubernetes cluster was started.
- Qwen3 4B metadata: `qwen3:4b`, 2,497,293,931 bytes, digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`, 4.0B parameters, Q4_K_M, context metadata 262,144. Ollama `/api/ps` showed no loaded model.
- M0.3: Java suite 9 tests, 0 failures/errors, 1 PostgreSQL integration assumption skipped because database variables were not set; Python suite 22 passed; frontend Vitest/jsdom 5 passed, TypeScript check/build passed, and full npm audit reported 0 vulnerabilities. M0.4 synthetic feasibility suite 13 passed. The earlier PostgreSQL proof passed 4 tests when its disposable database was available; the skipped assumption is not counted as a pass.
- New Ollama adapter uses strict structured output, context 2,048, max output 256, sequential request behavior, bounded timeout, evidence reference validation, generic provider errors, and explicit unload. Nineteen provider adapter/API cases cover request budgets, concurrency, strict schema, timeout/unavailable/protocol errors, malformed output, evidence semantics, and generic HTTP mapping.
- M0.4: thirteen synthetic fixture tests passed for evidence integrity/scope, replay, atomic workflow lease/fencing/retry/recovery, typed local REG persistence, scoped principal policy, bounded signal queries, simulated executor allowlist, and evaluator separation. No live fault action was attempted.
- Documentation link scan after these edits: 40 local links, zero broken.

## Conditional hardware blocker

On 2026-12-29, inventory reported 1,560,776 KiB free RAM (about 1.45 GiB) out of 16,832,090,112 bytes visible. The Qwen3 4B artifact is 2,497,293,931 bytes before runtime and context overhead. Real inference was therefore not attempted. Actual model latency, token throughput, inference peak RAM/CPU, context behavior, and real structured-response validity remain unmeasured. Do not download Qwen3 8B or the embedding model until 4B is qualified and safe headroom is demonstrated.

## Remaining review and qualification work

- REV-001 through REV-013 are tracked in the [PR #1 review findings ledger](../traceability/PR1_REVIEW_FINDINGS.md). REV-004 lifecycle verification remains open; REV-011 through REV-013 are open findings identified in the owner closeout instruction and checked against fixture code.
- GitHub Actions run [52752899802](https://github.com/yashnayan8795/sentinel/actions/runs/52752899802) succeeded on main commit `d420fa1eb679783dcac5604abfdc4c6c81b86d9e`. Both `lightweight-qualification` (Ubuntu) and `windows-portability` succeeded. The Ubuntu Java suite skipped the PostgreSQL integration assumption because explicit database variables were absent; the run did not provision PostgreSQL or establish a PostgreSQL qualification pass. The workflow scope is docs links, Java tests, Python provider tests, M0.4 fixture tests, frontend tests/typecheck/build, and Windows PostgreSQL safety guard tests.
- Repeat Qwen3 4B qualification only when fresh memory measurements demonstrate adequate headroom; unload the model after the single bounded run.
- The in-app browser runtime returned an empty browser inventory, so a real browser session was unavailable. The five jsdom tests exercise frontend states but do not substitute for a live browser-to-Java/Python journey.
- Five jsdom frontend tests and synthetic typed REG, scoped identity, and bounded signal-query fixtures pass. Production PostgreSQL REG/embedding/provenance, signed OIDC, real telemetry backends, protected evaluator isolation, measured resource pilot, and dedicated isolated lab remain open.
- Preserve owner acceptance and approval gates; no Phase 1 work, paid service, Kubernetes cluster, or live fault injection.

See the [Phase 0 execution ledger](../traceability/PHASE_0_EXECUTION_LEDGER.md) and [qualification status](../QUALIFICATION.md).
