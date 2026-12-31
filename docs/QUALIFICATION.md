# Qualification and constraints ledger

Some qualification gates have passed only for their recorded bounded evidence scope. Do not generalize a scoped pass to production capabilities. Hardware inventory remains baseline evidence, not measured capacity or isolation evidence. Record qualification ID, date, scope, environment, configuration/hashes, method, raw evidence reference, result, operating limits, reviewer, and unresolved issues. Allowed statuses are NOT_TESTED, PASS, CONDITIONAL_PASS, and FAIL.

## Hardware baseline

Reported snapshot: HP Pavilion 14-dv2xxx; Intel Core i5-1235U (10 cores/12 threads, 2P+8E); 16 GB RAM (15.7 usable, 3200 MT/s); integrated Intel Iris Xe (128 MB reported dedicated graphics, shared memory possible); 477 GB reported storage, 150 GB used, 327 GB free at capture; Windows 11 Home Single Language 64-bit. No dedicated GPU assumed. Virtualization, throughput, resource headroom, disk growth, and isolation are unmeasured. H1 resource-constrained development; 16 GB is not assumed sufficient for the combined stack.

Use staged development, replay, capture, and resumable sequential benchmark profiles. Full integration only within measured headroom or approved resources. Never lower isolation to fit hardware. Target zero mandatory recurring API/cloud charges; actual electricity/storage/compute costs are not zero. Paid resources need explicit approval.

M0.2 read-only host/tool capture, candidate technology compatibility matrix, proposed operating profiles, missing-prerequisite register, and exact command results are recorded in the [environment inventory](qualification/M0.2_ENVIRONMENT_INVENTORY.md). The capture confirms the CPU/RAM family but finds substantially less free space on the project `D:` volume than the old aggregate reported snapshot. Its virtualization indicators conflict. Docker Desktop was initially stopped, then temporarily started under the Phase 0 authorization for the bounded M0.3 database proof and returned to stopped state. Compatibility statements are documented upstream requirements, not locally demonstrated pairings. The proposed budgets are planning ceilings, not measured workload usage. This evidence does not retroactively convert the older aggregate snapshot into a measured qualification.

M0.3 executable proof evidence is recorded in [core technology qualification proofs](qualification/M0.3_CORE_PROOFS.md). Compatible Java, Python, frontend, PostgreSQL/pgvector/Flyway, and real browser-to-Java-to-Python proof scopes passed. QF-02 is PASS under the owner-authorized conditional Phase 0 acceptance. QF-03 remains NOT_TESTED under the explicit owner-approved conditional deferral; real inference was not attempted.

M0.4 synthetic feasibility evidence is recorded in [architecture and integration feasibility](qualification/M0.4_FEASIBILITY_PROOFS.md). Conditional fixture-level evidence does not promote QF-04/09/10/11 or simulated execution to a qualification pass. QF-04 through QF-12 retain their table statuses; live fault execution remains disabled.

## Qualification factors

| ID | Planned milestone | Required proof | Status |
|---|---|---|---|
| QF-01 | M0.2 | Hardware/virtualization/tools inventory | NOT_TESTED |
| QF-02 | M0.3/M1.1 | Compatible core startup/build and real browser-to-Java-to-Python integration | PASS for recorded bounded M0.3 evidence under owner-authorized conditional Phase 0 acceptance |
| QF-03 | M0.3/M5.3 | Structured reasoning quality, runtime/memory, frozen qualified model | NOT_TESTED |
| QF-04 | M0.4/M4.1 | Typed REG, embedding and provenance integrity | NOT_TESTED |
| QF-05 | M0.4/M1.3 | Scoped identity/access and denials | PASS for owner-reviewed bounded M1.3 browser/authorization evidence; no experiment grant qualification implied |
| QF-06 | M0.4/M2.2 | Scoped reproducible metrics/logs/traces | NOT_TESTED |
| QF-07 | M3.3 | Dedicated isolated lab and independently restricted execution | NOT_TESTED |
| QF-08 | M3.3 | Each approved fault family bounded applied/effect/cleanup; live disabled until qualified | NOT_TESTED |
| QF-09 | M1.2/M3.4 | Duplicate/restart/reconciliation safety | NOT_TESTED overall; owner accepted bounded M1.2 persistence/operation evidence; M3.4 reconciliation remains open |
| QF-10 | M2.3 | Frozen evidence replay integrity | NOT_TESTED |
| QF-11 | M5.1 | Protected evaluator/scoring and leakage tests | NOT_TESTED |
| QF-12 | M0.2/M5.3 | Measured model/workload/disk/time/cost and evaluation feasibility | NOT_TESTED |

Owner-reviewed Phase 1 evidence is recorded in [GitHub Actions run 52917739372](https://github.com/yashnayan8795/sentinel/actions/runs/52917739372) and [PR #4 remediation evidence](traceability/PR4_REMEDIATION.md). QF-05 is PASS for scoped OIDC identity, role and access-denial evidence. The owner accepts the QF-09 M1.2 slice for persistence across restart, idempotency, concurrent claims/fencing, bounded retry, and terminal operation state. QF-09 remains NOT_TESTED overall until M3.4 reconciliation, uncertain outcomes, experiment lifecycle and cleanup criteria are verified. QF-02 PASS, DOC-001 CLOSED, and the owner-approved conditional QF-03 deferral are unchanged.

## Constraints and open items

| ID | Constraint / required disposition | Status |
|---|---|---|
| FC-001 | Host/tool inventory and proposed profiles captured; virtualization indicators conflict; workload/resource headroom and isolation remain unmeasured | PARTIAL |
| FC-002 | Model throughput and memory | PENDING |
| FC-003 | Safe local fault execution before any live operation | PENDING |
| FC-004 | Qualified testbed before live acquisition | PENDING |
| FC-005 | Compatible dependency versions before related foundations | PENDING |
| FC-006 | Storage/telemetry consumption before full acquisition | PENDING |
| FC-007 | Pilot-informed sample size before held-out evaluation | PENDING |
| FC-008 | Explicit optional budget before paid activation; no budget approved | PENDING |
| FC-009 | Additional related work before novelty/publication; RV-001 targeted review done | OPEN |
| FC-010 | Sustainable weekly development capacity | PENDING |
| FC-011 | Redistribution/licensing conditions before public release | PENDING |
| DOC-001 | Owner approved derived candidate SHA-256 `64f443a0b71656096337d6c7fa63423a53a4a7af5b25825d7ead6570b1d2b114`; reconciliation and identity/traceability checks recorded. Original full FR descriptions and exact historical NFR wording remain unrecovered and are not represented as recovered. | CLOSED — derived replacement accepted with permanent provenance limitation |

No model version, performance target, sample size, provider cost, or research novelty is qualified by this baseline. M0.2 provides initial QF-01/QF-12 inventory evidence only; both gates remain NOT_TESTED because isolation and workload measurements are incomplete.

DOC-001 is closed by owner approval of the exact committed candidate hash above and recorded reconciliation/traceability checks. The catalogue is the authoritative derived replacement specification. Original full FR descriptions and exact historical NFR wording remain unrecovered permanently and are not represented as recovered. This documentation disposition does not promote technical qualification status. See the [Phase 0 handover and M1.1 entry-readiness register](traceability/PHASE_0_HANDOVER.md). QF-02 browser/core evidence is recorded in the M0.3 proof report and accepted under the previously authorized conditional Phase 0 disposition; this does not promote unrelated QF gates.
