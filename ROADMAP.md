# SENTINEL roadmap

The approved seven-phase, 30-primary-milestone roadmap is preserved. The owner approved exact M0.1-B candidate SHA-256 `64f443a0b71656096337d6c7fa63423a53a4a7af5b25825d7ead6570b1d2b114` as the derived replacement specification and authorized DOC-001 closure; original full wording remains unrecovered. QF-03 real inference is explicitly deferred by the owner to its model-dependent milestone, conditional on measured resource sufficiency, and remains NOT_TESTED. M0.3 browser/core evidence and QF-02 bounded acceptance are complete. PR #4 provides owner-reviewed bounded M1.1–M1.4 acceptance evidence; this does not qualify experiment grants, full reconciliation, real inference, or live fault execution. A/B are bounded M0.1 substeps and do not increase the primary count. See the [Phase 0 handover and entry-readiness register](docs/traceability/PHASE_0_HANDOVER.md).

| Phase | Milestone | Planned deliverable / acceptance focus | Dependency / gate | Status |
|---|---|---|---|---|
| P0 Foundation | M0.1 | Documentation/repository baseline, preserved decisions, exact catalogue and traceability, roadmap. A: docs-only provisional baseline; B: source reconciliation and audit. | M0.1-A review; M0.1-B reconciled catalogue and DOC-001 review | M0 engineering checkpoint OWNER_APPROVED; PR #1 MERGED; DOC-001 CLOSED for owner-approved derived candidate; original wording unrecovered |
| P0 | M0.2 | Hardware/compatibility inventory; verify resources, virtualization, candidates, profiles | M0.1; QF-01, QF-12 | IN_PROGRESS |
| P0 | M0.3 | Core technology proofs: Java, Python, React, PostgreSQL, provider | M0.2; QF-02, QF-03 | VERIFIED for bounded core scope; QF-02 PASS; QF-03 NOT_TESTED under owner-approved conditional deferral |
| P0 | M0.4 | Feasibility spikes: REG, identity, telemetry, replay, isolation/research separation; assign blockers | M0.2/M0.3; QF-04/05/06 | IN_PROGRESS |
| P1 Control Plane | M1.1 | Modular skeleton, versioned contracts, independent build/start | M0.3; QF-02 | ACCEPTED — bounded production foundation |
| P1 | M1.2 | PostgreSQL migrations, restricted credentials, durable operations and identity | M1.1; QF-09 | ACCEPTED — bounded persistence/operation slice; M3.4 reconciliation remains unqualified |
| P1 | M1.3 | Identity, scoped authorization/audit, denial checks | M0.4/M1.1; QF-05 | ACCEPTED — bounded OIDC/scoped-access evidence; QF-05 PASS for this scope |
| P1 | M1.4 | Functional authenticated workspace shell and operation status | M1.1–M1.3 | ACCEPTED — bounded authenticated workspace; no experiment grant authority |
| P2 System intelligence | M2.1 | Registry and environment/versioned topology | M1.4 | PLANNED |
| P2 | M2.2 | Scoped metrics/logs/traces and provenance/artifacts | M2.1; QF-06 | PLANNED |
| P2 | M2.3 | Healthy baselines and frozen replay semantics | M2.2; QF-10 | PLANNED |
| P2 | M2.4 | Manual incident, bounded typed diagnostics, initial deterministic/memory-free methods | M2.2/M2.3 | PLANNED |
| P3 Experiment orchestration | M3.1 | Plan revision, validation, approval, stable identities | M1.3/M2.1 | PLANNED |
| P3 | M3.2 | Deterministic executor simulation, unauthorized denials, abort/cleanup state | M3.1 | PLANNED |
| P3 | M3.3 | Isolated lab/Chaos Mesh adapters; gated before live activation | M3.2; QF-07/08 | PLANNED |
| P3 | M3.4 | Verified capture, controls, cleanup/recovery, evidence | M3.3; QF-09 | PLANNED |
| P4 REG/AI | M4.1 | Eight-part experience, relations, provenance, review, supersession | M0.4/M2.2; QF-04 | PLANNED |
| P4 | M4.2 | Hybrid retrieval and equivalent flat matched access | M4.1; QF-03 | PLANNED |
| P4 | M4.3 | Applicability, negative transfer, contradictions | M4.1/M4.2 | PLANNED |
| P4 | M4.4 | Competing predictions, current evidence, abstention | M2.4/M4.2 | PLANNED |
| P4 | M4.5 | Complete bidirectional workflow; engineer-owned remediation/validation | M3.4/M4.3/M4.4 | PLANNED |
| P5 Research/MVP | M5.1 | Evaluator, B0–B7/S1, protected labels, scoring/leakage | M4.5; QF-11 | PLANNED |
| P5 | M5.2 | Qualified dataset acquisition/challenges, verified truth, exclusions | M3.4/M5.1 | PLANNED |
| P5 | M5.3 | Independent pilot, model/config/partition/protocol freeze, sample sizing | M0.2/M5.1/M5.2; QF-03/12 | PLANNED |
| P5 | M5.4 | Held-out/reverse-transfer comparison, honest outcomes, artifacts | M5.3 | PLANNED |
| P5 | M5.5 | Research MVP acceptance: 44 P0, one testbed, bidirectional workflow, valid matched evaluation, safety | M5.4; Release A gate | PLANNED |
| P6 Prototype | M6.1 | FR-04/08/09 corrections, alerts, anomaly | M5.5 | PLANNED |
| P6 | M6.2 | FR-17/26/27 prioritization, interactive investigation, correlation | M5.5 | PLANNED |
| P6 | M6.3 | FR-47/48/50 dashboards, graph visualization, export | M5.5 | PLANNED |
| P6 | M6.4 | Independent second application, full P0/P1 acceptance, operational/NFR hardening | M6.1–M6.3; Release B gate | PLANNED |

Provisional effort only: MVP 475–775 active hours; prototype cumulative 655–1,095 hours, excluding unattended batch runtime. These are not promises and depend on qualification. No arbitrary calendar deadlines. Future release tags are proposals only and have not been created: v0.1.0-foundation, v0.2.0-evidence, v0.3.0-closed-loop, v0.5.0-research-mvp, v1.0.0-prototype.

Milestone flow: PLANNED -> DESIGN_REVIEWED -> IMPLEMENTATION_APPROVED -> IN_PROGRESS -> VERIFIED -> ACCEPTANCE_REVIEW -> ACCEPTED, with BLOCKED, CHANGES_REQUESTED, or DEFERRED as possible states. DOC-001 is closed only for the exact owner-approved derived candidate; source provenance limitations remain recorded. M0.2 inventory evidence and candidate profiles are recorded, while QF-01/QF-12 remain NOT_TESTED. M0.3/QF-02 entry conditions are satisfied under the owner-authorized conditional Phase 0 acceptance. M1.1–M1.4 are accepted for their bounded Phase 1 foundations; QF-09's M1.2 evidence does not qualify M3.4 reconciliation or full experiment lifecycle behavior.
