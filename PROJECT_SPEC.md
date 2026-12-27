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

There are 56 FR identities (44 P0, 9 P1, 3 P2) and 18 NFR categories. The owner-approved Option B catalogue revision `0.1-review` is preserved as a historical input. Its proposed per-ID bindings conflict with capability mappings supplied in the current Phase 0 prompt, so the replacement catalogue and DOC-001 traceability resolution are under owner review. Original FR descriptions remain SOURCE_TEXT_PENDING (not recovered); NFR category names are confirmed and exact original NFR wording remains SOURCE_TEXT_PENDING (not recovered). Numeric performance and workload targets remain pending measured qualification. Parent M0.1 remains NOT ACCEPTED, and feature implementation stays gated.

## Operating constraints

The reported development machine is an HP Pavilion 14-dv2xxx with Intel Core i5-1235U, 16 GB RAM, integrated Intel Iris Xe, and 327 GB free at the captured snapshot. These are not qualification measurements. The 16 GB machine is a resource-constrained H1 baseline; combined-stack capacity, virtualization, throughput, storage, and isolation remain unmeasured. Use separate development, replay, capture, and resumable sequential benchmark profiles. Do not lower isolation to fit hardware. Target zero mandatory recurring API/cloud charges; actual electricity, storage, and compute costs are not zero. Paid resources need explicit approval.
