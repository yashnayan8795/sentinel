# Phase 0 consolidated verification report (review candidate)

## Scope and disposition

This report consolidates available Phase 0 implementation and proof evidence on `phase0/qualification-review`. It is for review and does not self-accept Phase 0. M0.1/DOC-001 and G0 remain open; all QF-01 through QF-12 remain `NOT_TESTED`.

## Verified evidence

- M0.1 catalogue: 56 FR, 18 NFR, preserved identities and priorities; candidate, product, and matrix binding fields were compared. Original full FR wording and exact NFR source wording remain unavailable.
- M0.2: Windows PowerShell 5.1; Ollama 0.40.26/API; Helm 4.3.3; kubectl 1.34.1; Kustomize 5.7.1. No Kubernetes cluster was started.
- Qwen3 4B metadata: `qwen3:4b`, 2,497,293,931 bytes, digest `359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7`, 4.0B parameters, Q4_K_M, context metadata 262,144. Ollama `/api/ps` showed no loaded model.
- M0.3: Java/PostgreSQL integration 4 tests passed; Python suite 13 tests passed; frontend typecheck/build and production dependency audit passed; prior Java-to-Python loopback positive and downstream-unavailable behavior passed.
- New Ollama adapter uses strict structured output, context 2,048, max output 256, sequential request behavior, bounded timeout, evidence reference validation, generic provider errors, and explicit unload. Ten deterministic cases cover success/request bounds, provider timeout and unavailability, malformed envelope/JSON/schema, invalid evidence indices, and generic HTTP status mapping (502/503/504).
- M0.4: six synthetic fixture tests passed for evidence integrity/scope, replay, durable workflow state, simulated executor allowlist, and evaluator separation. No live fault action was attempted.
- Documentation link scan after these edits: 39 local links, zero broken.

## Conditional hardware blocker

At 2026-12-28 16:14 +05:30, Windows reported 2,194,348 KiB free RAM (2.09 GiB) out of 16,437,588 KiB visible. The Qwen3 4B artifact is 2,497,293,931 bytes before runtime and context overhead. Real inference was therefore not attempted. Actual model latency, token throughput, inference peak RAM/CPU, context behavior, and real structured-response validity remain unmeasured. Do not download Qwen3 8B or the embedding model until 4B is qualified and safe headroom is demonstrated.

## Remaining review and qualification work

- PR #1 currently has no review comments, submitted reviews, or inline review threads available through the GitHub connector. No `REV-001` through `REV-006` identifiers were found in the repository. Exact findings are needed to map and close those remediation items.
- Repeat Qwen3 4B qualification only when fresh memory measurements demonstrate adequate headroom; unload the model after the single bounded run.
- Browser-driven frontend journey, typed REG/embedding/provenance, OIDC, telemetry backends, protected evaluator isolation, measured resource pilot, and dedicated isolated lab remain open.
- Preserve owner acceptance and approval gates; no Phase 1 work, paid service, Kubernetes cluster, or live fault injection.

See the [Phase 0 execution ledger](../traceability/PHASE_0_EXECUTION_LEDGER.md) and [qualification status](../QUALIFICATION.md).