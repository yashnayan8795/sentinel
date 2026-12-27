# Qualification and constraints ledger

No qualification has passed. Hardware inventory is reported baseline evidence, not measured capacity or isolation evidence. Record qualification ID, date, scope, environment, configuration/hashes, method, raw evidence reference, result, operating limits, reviewer, and unresolved issues. Allowed statuses are NOT_TESTED, PASS, CONDITIONAL_PASS, and FAIL. A pass requires evidence and stated limits; initial spikes do not replace integrated verification.

## Hardware baseline

Reported snapshot: HP Pavilion 14-dv2xxx; Intel Core i5-1235U (10 cores/12 threads, 2P+8E); 16 GB RAM (15.7 usable, 3200 MT/s); integrated Intel Iris Xe (128 MB reported dedicated graphics, shared memory possible); 477 GB reported storage, 150 GB used, 327 GB free at capture; Windows 11 Home Single Language 64-bit. No dedicated GPU assumed. Virtualization, throughput, resource headroom, disk growth, and isolation are unmeasured. H1 resource-constrained development; 16 GB is not assumed sufficient for the combined stack.

Use staged development, replay, capture, and resumable sequential benchmark profiles. Full integration only within measured headroom or approved resources. Never lower isolation to fit hardware. Target zero mandatory recurring API/cloud charges; actual electricity/storage/compute costs are not zero. Paid resources need explicit approval.

## Qualification factors

| ID | Planned milestone | Required proof | Status |
|---|---|---|---|
| QF-01 | M0.2 | Hardware/virtualization/tools inventory | NOT_TESTED |
| QF-02 | M0.3/M1.1 | Compatible core startup and build | NOT_TESTED |
| QF-03 | M0.3/M5.3 | Structured reasoning quality, runtime/memory, frozen qualified model | NOT_TESTED |
| QF-04 | M0.4/M4.1 | Typed REG, embedding and provenance integrity | NOT_TESTED |
| QF-05 | M0.4/M1.3 | Scoped identity/access and denials | NOT_TESTED |
| QF-06 | M0.4/M2.2 | Scoped reproducible metrics/logs/traces | NOT_TESTED |
| QF-07 | M3.3 | Dedicated isolated lab and independently restricted execution | NOT_TESTED |
| QF-08 | M3.3 | Each approved fault family bounded applied/effect/cleanup; live disabled until qualified | NOT_TESTED |
| QF-09 | M1.2/M3.4 | Duplicate/restart/reconciliation safety | NOT_TESTED |
| QF-10 | M2.3 | Frozen evidence replay integrity | NOT_TESTED |
| QF-11 | M5.1 | Protected evaluator/scoring and leakage tests | NOT_TESTED |
| QF-12 | M0.2/M5.3 | Measured model/workload/disk/time/cost and evaluation feasibility | NOT_TESTED |

## Constraints and open items

| ID | Constraint / required disposition | Status |
|---|---|---|
| FC-001 | Actual workstation inventory; virtualization and measurements pending | PARTIAL |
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
| DOC-001 | Original full requirement definitions were not recovered. Prior replacement bindings conflict with mappings supplied in the current Phase 0 prompt; reconciled catalogue and owner review pending | RECONCILIATION_REVIEW / OWNER_APPROVAL_PENDING |

No model version, performance target, sample size, provider cost, or research novelty is qualified by this baseline.

DOC-001 is a documentation traceability gate, separate from technical qualification. The prior replacement resolution is reopened for reconciliation against the current prompt mappings. This does not change any QF status, recover original source wording, or accept parent M0.1. Owner review remains required.
