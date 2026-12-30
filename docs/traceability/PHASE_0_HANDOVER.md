# Phase 0 owner handover and M1.1 entry readiness

## Owner approval and merge disposition

The project owner approved the delivered M0 engineering foundation, merged PR #1, and subsequently approved the exact derived M0.1-B candidate with SHA-256 `64f443a0b71656096337d6c7fa63423a53a4a7af5b25825d7ead6570b1d2b114`. DOC-001 is closed for that derived replacement specification. Original full FR descriptions and exact historical NFR wording remain unrecovered and are not represented as recovered. This owner disposition does not promote a QF status.

GitHub Actions run [52752899802](https://github.com/yashnayan8795/sentinel/actions/runs/52752899802) completed successfully on the merged main commit. The Ubuntu `lightweight-qualification` job and Windows `windows-portability` job both succeeded. The configured scope covered documentation links, Java unit/bridge tests, Python provider tests, M0.4 fixture tests, frontend tests/typecheck/build, and Windows PostgreSQL safety guards. The Java PostgreSQL integration assumption was skipped because its explicit database environment variables were absent. The run did not provision PostgreSQL and is not a PostgreSQL qualification pass.

## Delivered and verified work

- PR #1's merge and the owner-approved M0 engineering checkpoint are recorded separately from qualification status.
- REV-001 through REV-010 remediation and local regression evidence are retained in [PR review findings](PR1_REVIEW_FINDINGS.md), with remaining scope limits.
- The successful workflow run and exact job scope are now recorded; its PostgreSQL integration skip remains explicit.
- M0.3 disposable Java, Python, frontend, database, and loopback bridge proofs and M0.4 synthetic feasibility results remain scoped to their evidence reports. QF-02 is PASS for bounded core/browser evidence under the owner-authorized conditional Phase 0 acceptance; QF-03 remains NOT_TESTED under explicit owner-approved deferral; other gates are unchanged.
- Four historical Phase 0 source packets are preserved, byte-for-byte, under [docs/archive/phase-0](../archive/phase-0/README.md).
- Qualification sources, regression tests, dependency locks, wrappers, migrations, scripts, and workflow remain in their qualification boundary.

## Entry-readiness register

| Item | Current evidence/status | M1.1 effect | Conditional deferral disposition | Later scope / approval or resource need |
|---|---|---|---|---|
| M0.1-B and DOC-001 | Owner approved exact candidate hash above; identity and reconciliation checks are recorded. Original complete FR wording and exact NFR wording remain unrecovered. | DOC-001 CLOSED for the derived replacement. | Not applicable. | Provenance limitation remains permanent; exact source wording must not be claimed recovered. |
| M0.2 | Inventory and candidate profiles are recorded. Virtualization indicators conflict; workload/resource headroom and isolation are unmeasured. QF-01 and QF-12 are `NOT_TESTED`. | Does not independently replace the explicit M0.3/QF-02 gate; unresolved M0.2 dependencies remain visible and may constrain safe startup. | No deferral approved. Determine under M0.3/owner review whether each remaining item blocks the foundation; do not claim qualification. | QF-01/QF-12 evidence and measured profiles; suitable host resources if needed. |
| M0.3 and QF-02 | Local browser journey and GitHub Actions run 52778314598 passed; all configured workflow jobs succeeded and browser service shutdown succeeded. | M0.3 VERIFIED and QF-02 PASS for the bounded core startup/build and browser integration scope under the owner-authorized conditional Phase 0 acceptance. M1.1 entry prerequisite satisfied. | No QF-02 deferral. | Preserve scope and limits in `M0.3_CORE_PROOFS.md`; other QF gates remain at their owning milestones. |
| QF-03 real inference | `NOT_TESTED`; inference was not attempted because measured RAM was below model artifact size before runtime overhead. | Owner explicitly approved deferral to the appropriate model-dependent milestone, conditional on sufficient measured hardware resources. Real inference remains disabled. | Approved conditional deferral; not a qualification pass and no architecture change. | Retry only with fresh measured safe headroom. No larger/embedding model download or paid resource. |
| REV-004 PostgreSQL lifecycle | Bounded pinned-image lifecycle, Flyway migration, persistence/restart, restricted roles, cleanup and absence checks passed on 2026-12-30; trust authentication was removed. | Evidence is recorded in M0.3 proof report; this is not production database qualification. | Resolved for bounded proof scope. | Ordinary CI still records that DB integration is skipped unless configured. |
| REV-011 through REV-013 | Resolved in synthetic M0.4 fixtures with a conditional concurrent result update, immutable frozen evidence metadata, and normalized UTC telemetry ordering; regressions passed. | These fixes do not qualify production persistence, evidence storage, or telemetry. | Fixture findings resolved; QF statuses remain independent. | Preserve isolation from future production modules. |
| Other architecture/qualification dependencies | QF-01 and QF-04 through QF-12 remain `NOT_TESTED`; M0.4 fixture results are conditional and scoped. QF-07/QF-08 keep live execution disabled; QF-11 protects evaluator separation; QF-09/QF-10 remain future integrated dependencies. | Do not defer QF-02 or change the M1.1 prerequisite. No live fault actions are authorized. | Only QF-03 has an explicit owner-approved conditional deferral. No blanket deferral is granted. | Keep each gate with its owning milestone; preserve safety and approved architecture. |

This register does not assert that all Phase 0 qualification is complete. Where a row says a limitation may be handled at a later milestone, that is a dependency mapping, not a QF pass or automatic deferral approval.

## Phase 1 continuation

The conditional owner disposition is satisfied for entry to Phase 1. QF-02 is not reopened. M1.1 through M1.4 implementation and their distinct milestone acceptance reviews are tracked in [Phase 1 implementation and verification](PHASE_1_IMPLEMENTATION.md). QF-05/QF-09 evidence from Phase 1 is recorded there but remains subject to the applicable qualification and owner acceptance gates.

## Traceability archival disposition

Retain `M0.1_B_FINAL_CANDIDATE.md`, `M0.1_B_DISCREPANCY_RESOLUTION.md`, and `M0.1_B_RECONCILIATION_REVIEW.md` after DOC-001 closure as provenance and reconciliation evidence. The owner approved the exact derived candidate hash recorded above; original wording remains unrecovered. Do not create a second normative requirements specification; the active product requirements and matrix remain the current working catalogue/traceability locations, with their source and approval limitations stated.

## Production boundary

`qualification/core/`, `qualification/feasibility/`, and `scripts/qualification/` are evidence and disposable proof areas. Future production modules must not import, package, or depend on qualification fixture implementations. Reuse concepts only through separately designed, reviewed production contracts; do not copy fixture code as production implementation.
