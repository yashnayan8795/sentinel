# SENTINEL project specification

## Purpose and users

SENTINEL is an independent, system-agnostic Intelligent Reliability Engineering Platform for SRE, backend, and platform engineers. The product is a web engineering workspace for controlled reliability experiments, evidence-backed incident investigations, versioned reliability knowledge, and closed-loop learning. AEGIS is a preferred independently developed testbed, not a dependency or code source. Online Boutique is a fallback candidate; compatible public benchmarks may complement evaluation. Employer assets, accounts, and telemetry are excluded.

The provisional research hypothesis is that context-sensitive, intervention-grounded, contrastive reliability knowledge transfer can improve evidence-grounded RCA over conventional experiment-report RAG, especially as systems evolve. Novelty and performance are unqualified; negative and inconclusive outcomes are valid. Historical evidence proposes hypotheses and never proves a current diagnosis by itself.

## Product shape

Ten logical modules: system discovery; observability; hypothesis intelligence; experiment orchestration; incident investigation; causal reasoning and verification; remediation and validation; Reliability Experience Graph (REG); governance/security; engineering workspace including research. These are domain responsibilities, not prescribed service boundaries.

REG experience is modeled as e=(C,I,B,O,H,V,P,A): context, intervention, baseline, observations, hypotheses/predictions, verification, provenance, and applicability. Observation, intervention, hypothesis, prediction, and verified finding remain distinct. Source, verification, and lifecycle states are independent; contradictions and supersession are retained. Transfer checks version, topology, configuration, workload, and evidence compatibility.

## Scope and delivery gates

**Release A — Research MVP:** all 44 P0 requirements in simplest complete forms; one qualified independent application; complete approved live and reverse-transfer workflow; protected, reproducible, matched evaluation; and no critical governance or safety defect.

**Release B — comprehensive production-oriented prototype:** all 44 P0 plus 9 P1 requirements; two independently developed applications; applicable qualified NFRs; deployment/recovery documentation; and independent replication. This is not certification for unrestricted production execution.

P2 remains deferred: scheduled experiment campaigns (FR-18), cross-application experience transfer (FR-35), and automated source-code patch generation (FR-40). Engineers own application code edits. No unrestricted autonomous remediation or unapproved fault families.

Initial intervention families are targeted bounded network latency, service unavailability, and bounded resource saturation (CPU is an initial candidate). MVP incident initiation is manual; alerts and automated detection are P1. Exact-plan human approval is mandatory; configuration changes require new approval.

## Requirements and current status

There are 56 FR identities (44 P0, 9 P1, 3 P2) and 18 NFR categories. The owner approved the exact derived M0.1-B candidate hash recorded in the Phase 0 handover and authorized DOC-001 closure. Original FR descriptions and exact NFR wording remain SOURCE_TEXT_PENDING and unrecovered. M0.3 and QF-02 are PASS for bounded core startup/build and real browser-to-Java-to-Python evidence under the owner-authorized conditional Phase 0 acceptance. QF-03 remains NOT_TESTED under explicit conditional deferral. M1.1–M1.4 are owner-accepted for bounded production foundation, persistence, identity/access, and workspace scopes. QF-05 is PASS for the owner-reviewed Phase 1 identity/access evidence. QF-09 remains NOT_TESTED overall; its bounded M1.2 persistence evidence is owner-accepted, while M3.4 reconciliation and complete experiment lifecycle criteria remain open. See the [Phase 1 implementation record](docs/traceability/PHASE_1_IMPLEMENTATION.md) and [Phase 0 handover](docs/traceability/PHASE_0_HANDOVER.md).

## Operating constraints

The reported development machine is an HP Pavilion 14-dv2xxx with Intel Core i5-1235U, 16 GB RAM, integrated Intel Iris Xe, and 327 GB free at the captured snapshot. These are not qualification measurements. The 16 GB machine is a resource-constrained H1 baseline; combined-stack capacity, virtualization, throughput, storage, and isolation remain unmeasured. Use separate development, replay, capture, and resumable sequential benchmark profiles. Do not lower isolation to fit hardware. Target zero mandatory recurring API/cloud charges; actual electricity, storage, and compute costs are not zero. Paid resources need explicit approval.
