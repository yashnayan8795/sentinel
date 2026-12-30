# SENTINEL — Approved design handoff for M0.1

**Owner:** Yash Nayan  
**Baseline date:** 26 December 2026  
**Status:** Stages 1–10 approved; decisions D-001–D-134 accepted. M0.1 specified, neither implemented nor accepted.  
**Purpose:** Portable source packet for the documentation-only M0.1 task. This is not a repository, a qualification report, a new decision approval, or evidence of working software.

## How to use this packet

Use this packet and the owner's original Stage 3/5 requirement catalogue to author the repository documentation. This packet consolidates the approved intent in portable form; the decision register below is a faithful concise transcription/paraphrase, not represented as a verbatim transcript. Preserve exact original statements if available. If any statement conflicts with a source approval, stop and request review. Do not fill gaps with invented requirements. No feature work, installations, remote repository creation, live intervention, or benchmark execution is authorized by this packet.

**DOC-001 is OPEN:** the complete original FR descriptions could not be recovered. All 56 IDs and their priority allocation are confirmed, as are the later-confirmed P1/P2 capability names and all 18 NFR categories. Obtain the original Stage 3/Stage 5 catalogue (or an explicitly owner-approved replacement preserving identities/priorities and approved intent) before accepting M0.1. Do not silently replace it. No quantitative performance claims, versions, sample sizes, provider costs, or scientific novelty are qualified yet.

## 1. Product specification

SENTINEL is an independent system-agnostic Intelligent Reliability Engineering Platform for SRE, backend and platform engineers. It provides a web engineering workspace for controlled reliability experiments, evidence-backed investigations, versioned reliability knowledge and closed-loop learning. AEGIS is a preferred independently developed testbed, not a dependency or a code source; qualify Online Boutique as fallback and use compatible public benchmarks for complementary evaluation. No employer assets, accounts or telemetry.

Main hypothesis: context-sensitive, intervention-grounded, contrastive reliability knowledge transfer improves evidence-grounded RCA over conventional experiment-report RAG, particularly with system evolution. Novelty is provisional; negative or inconclusive results are valid. Historical evidence proposes hypotheses, never automatically proves a current diagnosis.

Ten logical product modules: system discovery; observability; hypothesis intelligence; experiment orchestration; incident investigation; causal reasoning and verification; remediation and validation; REG (Reliability Experience Graph); governance/security; engineering workspace including research. Logical modules are not ten microservices.

Release A: Research MVP, all 44 P0 requirements in simplest complete forms, one qualified independent application, approved live and reverse-transfer workflow, protected and reproducible matched evaluation, critical governance/safety defects block acceptance. Release B: comprehensive production-oriented prototype, 44 P0 + 9 P1, two independently developed applications, qualified applicable NFRs, deployment/recovery documentation and independent replication. Not a certification for unrestricted production execution. P2 deferred: scheduled experiment campaigns, cross-application experience transfer, automated source-code patch generation. Engineer owns application code edits. No unrestricted autonomous remediation or unapproved fault families.

Initial interventions: targeted bounded network latency, service unavailability and resource saturation (initial CPU candidate). Manual incident initiation for MVP; alerts/detection in P1. Human approval of the exact plan is mandatory; configuration changes require new approval.

## 2. Architecture, security and data

- Modular Java 21/Spring Boot Control Plane: authoritative application workflows, authorization, durable state and persistence. Simplified hexagonal architecture, domain-specific responsibilities and explicit ports/adapters.
- Separate Python FastAPI/Pydantic Intelligence Runtime; bounded reasoning orchestration, statistical features, retrieval and interpretation. Separate isolated deterministic Fault Executor; no model dependency or AI privilege. Separate on-demand Python Research Evaluator and independently restricted ground-truth storage. React/TypeScript web workspace.
- PostgreSQL/Flyway: authoritative state, typed relational REG relationships and pgvector (no separate graph DB initially). Separate restricted runtime/migration credentials. Metadata references immutable content-addressed artifacts; frozen research evidence protected from operational retention. Exact schemas and migration layouts are milestone designs, not preexisting files.
- Versioned REST/OpenAPI/JSON Schema, asynchronous long operations. Stable operation identities, bounded retries, leases, fencing, short transactional state transitions and reconciliation. Do not claim exactly-once external effect. Abort/cleanup still available after approval expiry; unresolved cleanup quarantines environment.
- Keycloak OIDC and Spring Security; per-application/environment authorization. Explicit access scopes, audit trail, redaction, least privilege. Typed diagnostic APIs only; no arbitrary SQL/shell/URL or unrestricted network capability from AI. An exact-plan grant binds revision, target, environment, limits, validity and identity; independently validate before execution. No direct model access to execution credentials or Docker socket.
- OpenTelemetry Collector, Prometheus, Loki, Tempo via scoped telemetry adapters. Chaos Mesh is first adapter candidate; live only after isolated dedicated Kubernetes (prefer dedicated Linux VM/host) and each approved family pass qualification. kind is a candidate, not automatically a security boundary. A simulation is not permitted to perform live actions.
- Core services in Docker Compose with separate lab environment. Separate capture and evaluation, run only required services; freeze artifacts for replay. Research evaluator labels, model weights, credentials and raw telemetry outside agent-accessible mounts and normal Git history.
- Proposed domain packages: applications, topology, observability, evidence, experiments, investigations, verification, knowledge, remediation, governance, research, platform, shared (only common primitives). Control Plane owns evidence references and domain state. Artifact store behind local content-addressed interface.
- REG logical experience e=(C,I,B,O,H,V,P,A): versioned context, intervention, baseline, observations, hypotheses/predictions, verification, provenance, applicability. Distinguish observation, intervention, hypothesis, prediction and verified finding. Keep source, verification and lifecycle states independent, retaining contradictions and supersession. Version/topology/configuration/workload/evidence compatibility before transfer. Reviewed experience promotion; no automatic trust promotion.
- Conceptual experiment state: draft -> validated -> awaiting approval -> exact revision approved -> executing -> verifying -> cleanup/recovery -> terminal recorded outcome. Reject/expire before execution; abort/fail/unknown require reconciliation and cleanup; unresolved cleanup quarantines. Investigation: initiate -> capture context/evidence -> retrieve -> formulate competing hypotheses -> evaluate measurable predicates -> conclusion or abstention -> review and optional approved follow-up.

## 3. AI and research strategy

Use one bounded orchestrator, specialized functions, direct versioned provider interfaces, explicit steps, Pydantic schemas and referential/domain validation. No unrestricted agents or premature LangGraph dependency. Prompt templates, structured reasoning decisions and execution metadata versioned. Qwen3 4B quantized for development, Qwen3 8B quantized preferred primary candidate subject to pilot; Qwen3-Embedding-0.6B versioned (initial 1,024-dimensional representation), controlled reindex; larger/other models only qualified comparisons. Ollama local-first, external API optional and approval/budget/data controls required. Validation-based freeze before held-out, no silent fallback. CPU-first, one concurrent request, 2,048–4,096-token development contexts; final context/output/tool/deadline budgets set by validation; deadline wins. All retrieved content untrusted; credentials inaccessible, redaction, adversarial tests, independent semantic and authorization checks. Deterministic applicability and diversification; semantic/structured/bounded graph retrieval; transparent rank, context coverage, hard incompatibility. Competing measurable predictions supported/contradicted/unknown/inapplicable, current evidence required. Interpretable statistical processing and deterministic prioritization initially; defer learned rank, advanced causal discovery and probabilistic information gain. No model retraining or autonomous trust escalation.

Primary RQ: S1 vs B4 evidence-grounded RCA accuracy. Secondary: applicability/negative transfer, contrastive verification/unsupported conclusions, efficiency with quality, graph contribution vs matched flat representation, reverse experiment selection. EG-Acc = correct initiating component/dependency AND correct mechanism AND sufficient current evidence / all eligible assigned cases including abstentions, unsupported guesses and method failures. Predefined rubric, blind method scoring and independent human review where necessary; model judge only supplementary. Ground truth requires actual intervention, effect and verified causal interpretation (control/recovery where necessary); an injection status alone is insufficient. Record invalid acquisitions per predeclared independent QC, not performance-based; deliberately reduced evidence may still be eligible; no-fault separate. Protected manifest/labels, avoid leakage through IDs, file names, telemetry annotations or executor journals. Preserve legitimate diagnostic evidence.

Methods:
- B0 conventional deterministic statistical/topology RCA;
- B1 standalone LLM;
- B2 bounded agentic RCA no memory;
- B3 incident-report RAG;
- B4 experiment-report RAG (primary comparator);
- B5 flat structured experience retrieval retaining equivalent information, applicability and contrastive verification; no graph traversal;
- B6 full REG except diagnostic applicability;
- B7 full REG except explicit contrastive prediction testing;
- S1 full REG.

All variants share comparable eligible cases, current evidence, comparable history where enabled, model/settings/budgets/tools as applicable; document intentional differences; common independent scoring and safety. Ablations retain authorization/evidence integrity. Compare paired observational vs interventional source information where feasible rather than confounding report quality. R0 static catalog, R1 random eligible, R2 incident-driven follow-up, equal policy-compliant budget, start from equivalent knowledge, evaluate fresh future incidents separately; completed bidirectional workflow mandatory but statistically conclusive reverse-transfer comparison extension.

Independently generated incident is primary unit, track clustered scenario lineage/version/template/batch; no inflated sample by repeats. Group-aware chronological development/validation/held-out; prior history permissible for recurrence with independent new acquisition. Frozen historical knowledge, no test updates or tuning. Separate sequential closed-loop episodes. Capture live telemetry from qualified lab and freeze replay for matched comparisons; replay adapters preserve scoped tool semantics. Live physical validation is separately mandatory. T-01 recurrence; T-02 workload/severity; T-03 different target; T-04 architecture/config evolution; T-05 conflicting/stale history; T-06 unseen mechanism/pattern (offline if unapproved live mechanism); T-07 incomplete telemetry; T-08 no fault. Initial single fault benchmark, compound/cross-app deferred.

Primary directional hypothesis H0 delta <= 0 vs H1 delta > 0. Proposed one-sided alpha .05 and two-sided 95% CI, 80% power; predeclared paired test appropriate to group dependence, exact McNemar if independent pairs, cluster-aware inference where necessary, Holm adjustment for defined confirmatory secondary family. Pilot independent of held-out estimates discordance, cost and practical effect, no arbitrary n; approximate estimates are planning only. Record paired negative-transfer loss among comparator successes, distinguish abstention/wrong/unsupported/failure and report beneficial transfer, net difference; undefined if comparator zero successes. Secondary diagnostic, evidence, coverage, abstention, retrieval, inquiry cost, latency, tokens, repeatability, cleanup metrics. One primary predesignated run per method, repeat subset separately if feasible. No silent post-freeze model changes or selective case exclusion. Record all hashes, testbed commits, container digests, workload seeds, prompts, models, embedding settings, knowledge snapshot, schema versions, budgets, scoring and statistical versions, results. No publishable performance or novelty claimed. RV-001 targeted literature review completed, further related-work validation prior to publication; prior work already addresses staging interventions, learned causal propagation, historical retrieval/graphs and agents. Reassess novelty and claims, graph storage not research prerequisite. Preliminary feasibility study acceptable as workflow evidence if honest about low power, not conclusive validation.

## 4. Hardware and operating baseline

Verified screenshot: HP Pavilion 14-dv2xxx, Intel Core i5-1235U (10 cores/12 threads, 2P+8E; processor spec), 16 GB RAM (15.7 usable, 3200 MT/s), integrated Intel Iris Xe (128 MB reported dedicated graphics, shared memory possible), 477 GB reported storage, 150 GB used, 327 GB free at capture, Windows 11 Home Single Language 64-bit. No dedicated GPU assumed; actual virtualization, throughput, resource and isolation measurements outstanding. H1 resource-constrained development. 16 GB cannot be assumed adequate for the combined stack; operate development (core and fixtures), replay (model only with necessary components), capture (model inactive; qualified isolated lab), benchmark (resumable sequential), full integration only within measured headroom or additional approved resources. Never lower isolation to fit hardware. No forced upgrades, target zero mandatory recurring API/cloud charges, actual electricity/storage/compute costs not zero. Paid resources need explicit approval. Local machine constraints not measured qualification passes.

## 5. Approved decision register (compact approved-intent transcription)

Status: all identifiers below approved. Exact original approval text, where accessible, takes precedence over this compact transcription. No decisions are superseded silently. D-105–D-120 include subsequent accepted HP Pavilion refinements.

### Stage 1
- D-001 — Primary objective: industry-grade product with research contribution.
- D-002 — AEGIS: independent platform using AEGIS as testbed.
- D-003 — Level of autonomy: human-approved execution.
- D-004 — Primary research: closed-loop reliability knowledge transfer.
- D-005 — Infrastructure: local-first with optional cloud and LLM APIs.
- D-006 — Development ambition: comprehensive production-oriented prototype.

### Stage 2
- D-007 — REG central proposed research contribution.
- D-008 — Bidirectional experiment-to-incident and incident-to-experiment learning.
- D-009 — Hybrid GenAI, deterministic algorithms, statistical ML and graph reasoning.
- D-010 — Integrate established observability and fault injection tools.
- D-011 — Evaluate AEGIS alongside independent public applications/benchmarks.
- D-012 — Historical knowledge as hypotheses, not current root-cause proof.
- D-013 — Blinded evaluation, comparable baselines, held-out failures, negative-transfer testing.
- D-014 — Provisional novelty pending targeted literature validation.

### Stage 3
- D-015 — System-agnostic reliability intelligence and orchestration.
- D-016 — SREs, backend and platform engineers prioritized.
- D-017 — Web engineering workspace, not chatbot-first.
- D-018 — Ten logical product modules, no premature deployment boundaries.
- D-019 — Versioned application/environment/architecture intelligence.
- D-020 — Evidence-backed investigation, contradiction, uncertainty and abstention.
- D-021 — Policy validation, exact-plan approval, bounded execution, abort and cleanup.
- D-022 — Engineer-owned code changes with AI-assisted recommendations/validation.
- D-023 — Durable provenance, applicability, review, contradiction and supersession.
- D-024 — Research workspace and reproducible comparative evaluation first-class.
- D-025 — Research MVP before comprehensive prototype.
- D-026 — Stage 3 FR/NFR baseline provisionally adopted for Stage 5 prioritization.

### Stage 4
- D-027 — Refined novelty: context-sensitive, intervention-grounded, contrastive transfer rather than broad chaos/RCA combination.
- D-028 — Eight-part logical REG experience model.
- D-029 — Separate observations, interventions, hypotheses, predictions, verified findings.
- D-030 — Version, topology, configuration, workload and evidence applicability.
- D-031 — Competing hypotheses with distinguishable predictions tested on current evidence.
- D-032 — Independent source, verification and lifecycle states, retaining contradictions/provenance.
- D-033 — Harmful historical transfer first-class research/product concern.
- D-034 — Human-approved follow-up experiments from unresolved diagnostic questions.
- D-035 — Deterministic prioritization first; defer probabilistic information-gain optimization.
- D-036 — Evidence-grounded RCA accuracy primary endpoint.
- D-037 — Matched conventional RAG, flat structured experiences and component ablations.
- D-038 — Within-system transfer and architecture evolution before cross-application.
- D-039 — RV-001 targeted review completed; novelty provisional and further validation before publication.
- D-040 — Negative/inconclusive results valid; no forced improvement or graph storage commitment.

### Stage 5
- D-041 — Separate Research MVP and comprehensive prototype delivery/acceptance gates.
- D-042 — 44 P0 requirements in simplest complete forms.
- D-043 — 9 P1 requirements after core research workflow.
- D-044 — Defer scheduled campaigns, cross-application experience transfer, code patch generation.
- D-045 — Network latency, service unavailability, bounded resource saturation.
- D-046 — Manual incident initiation MVP; alerts/automated detection P1.
- D-047 — Functional minimal web workspace before advanced dashboards.
- D-048 — AEGIS preferred, independent public fallback.
- D-049 — Matched baselines, graph/flat, applicability and contrastive ablations.
- D-050 — Unauthorized execution, uncontrolled failed cleanup and critical governance defects release-blocking.
- D-051 — Reproducible bidirectional workflow and valid evaluation regardless of research result.
- D-052 — All 18 NFRs, incremental maturity and hardware qualification.
- D-053 — Prototype: >=2 independently developed applications, P0/P1, governance/recoverability/deployment.
- D-054 — Explicit justification and decision review for scope expansion.

### Stage 6
- D-055 — Modular Java Control Plane, separate Python Intelligence Runtime, independently isolated deterministic Fault Executor.
- D-056 — Separate on-demand Research Evaluator, protected ground truth.
- D-057 — Domain-oriented simplified hexagonal architecture and module boundaries.
- D-058 — Java 21/Spring Boot, Python/Pydantic/FastAPI, React/TS; compatible versions pinned after qualification.
- D-059 — PostgreSQL authoritative, Flyway, restricted runtime credentials.
- D-060 — Typed relational graph and pgvector, no separate graph DB initially.
- D-061 — Evidence metadata vs immutable content-addressed artifacts, provenance/frozen snapshots.
- D-062 — Versioned REST/OpenAPI/JSON Schema, asynchronous long operations.
- D-063 — PostgreSQL state machines, stable operation identities, leases/fencing, bounded retries, reconciliation.
- D-064 — OpenTelemetry Collector, Prometheus, Loki, Tempo through scoped adapters.
- D-065 — Qualify Chaos Mesh for approved families in disposable isolated test cluster.
- D-066 — No direct AI privilege, independently validate exact-plan grants.
- D-067 — Spring Security/OIDC/Keycloak and scoped application authorization.
- D-068 — Versioned local Ollama/optional external model interfaces.
- D-069 — Docker Compose core and dedicated Kubernetes live test environment.
- D-070 — Independent monorepo, shared contracts, qualification gates before reliance on architecture.

### Stage 7
- D-071 — Single bounded orchestrator, specialized functional roles, no unrestricted autonomous agents.
- D-072 — Direct interfaces, Pydantic, explicit steps; defer LangGraph/multi-agent until justified.
- D-073 — Qwen3 8B initial reasoning candidate, 4B dev fallback, larger/alternative comparison.
- D-074 — Qwen3-Embedding-0.6B versioned, controlled reindex.
- D-075 — Schema-constrained output, referential and independent domain/semantic validation.
- D-076 — Versioned prompts/structured reasoning decisions for reproducibility.
- D-077 — Semantic retrieval, structured filtering, bounded graph traversal and provenance.
- D-078 — Hard incompatibility gates, context coverage, transparent ranking and competing alternatives.
- D-079 — Measurable contrastive predictions, support/contradiction/unknown/inapplicable, current evidence needed.
- D-080 — Typed scoped Control Plane tools; no unrestricted execution/network.
- D-081 — Interpretable statistics/deterministic prioritization; learned rank, advanced causal/optimization deferred.
- D-082 — Reviewed versioned experience accumulation; no continuous foundation-model retraining/autonomous trust.
- D-083 — Token/tool/context/concurrency/deadline limits outside LLM.
- D-084 — Retrieved content untrusted, independent tool authorization/evidence verification/redaction/adversarial tests.
- D-085 — Validation-selected primary model/configuration frozen before held-out.
- D-086 — Matched settings/equivalent history/protected labels/controlled ablations.

### Stage 8
- D-087 — S1 vs B4 EG-RCA accuracy primary confirmatory comparison.
- D-088 — Independent incident unit, account for scenario groups.
- D-089 — AEGIS preferred, Online Boutique public candidate, complementary benchmarks.
- D-090 — Approved three live families across workload, severity, topology, knowledge and telemetry; no-fault separate.
- D-091 — Independent verified intervention/effect and predefined causal/evidence criteria.
- D-092 — Agent-facing vs protected evaluator data; explicit leakage testing.
- D-093 — Group-aware chronological partitions, no held-out tuning post-freeze.
- D-094 — Frozen knowledge comparison vs sequential learning separate.
- D-095 — B0–B7 and S1, matched conditions/information, documented differences.
- D-096 — Equivalent flat baseline retains applicability and contrastive verification to isolate graph retrieval.
- D-097 — Separate graph/applicability/contrast ablations, preserve safety/evidence validation.
- D-098 — Binary EG-RCA endpoint, predefined rubric, secondary diagnostic/retrieval/uncertainty/efficiency.
- D-099 — Paired harmful and beneficial transfer, abstention vs wrong, stale/contradictory history.
- D-100 — Incident-driven vs static/random eligible experiment prioritization, equivalent budgets.
- D-101 — Predeclared paired analysis, effect sizes/CIs/group-aware inference/multiplicity control.
- D-102 — Pilot power and hardware based sample size, no arbitrary case count.
- D-103 — Versioned manifests, frozen replay/live operational validation, reproducible scoring/analysis.
- D-104 — Valid reproducible evaluation, independent governance, complete bidirectional workflows without favorable results required.

### Stage 9
- D-105 — Mandatory local resource-aware staged operational profiles.
- D-106 — HP Pavilion 16 GB H1 initial baseline; actual hardware/resource limits qualify; 16/32/64 GB profiles planning only.
- D-107 — Separate live acquisition and frozen replay inference by default.
- D-108 — Prefer dedicated Linux VM/host; no live execution before isolation and independent authorization.
- D-109 — Online Boutique contingency, independent application replication prototype gate.
- D-110 — Qwen3 4B daily dev, retain 8B primary candidate, qualify quality/throughput/memory.
- D-111 — CPU-first, sequential, compact development contexts, external deadlines, qualify concurrency.
- D-112 — Resumable sequential batch evaluation, stable identities and frozen configuration.
- D-113 — Bounded active telemetry, immutable referenced research evidence.
- D-114 — Measured capacity, vertical slices and distinct delivery gates.
- D-115 — Target zero mandatory recurring API/cloud charges; explicit budget for paid services.
- D-116 — Independent personal infrastructure, public/authorized assets and code.
- D-117 — Qualify/pin compatible versions, dependencies and controlled updates.
- D-118 — Twelve qualification spikes before relying on assumptions.
- D-119 — Preserve P0/P1, research and safety controls; defer unnecessary infra/advanced AI.
- D-120 — Carry constraints ledger, conditional hardware/power/cost/novelty until qualified.

### Stage 10
- D-121 — Consolidated blueprint; preserve D-001–D-120 and outstanding qualifications.
- D-122 — Independent monorepo with separated Control Plane, Intelligence Runtime, Fault Executor, Evaluator and workspace.
- D-123 — Retain original FR/NFR identities, reconcile exact catalogue, trace through implementation/acceptance.
- D-124 — Seven phases, 30 primary milestones, bounded sub-milestones permitted.
- D-125 — Qualification-first before relying on relevant assumption.
- D-126 — Evidence-first investigation, controlled experiments, complete REG loop before advanced product capabilities.
- D-127 — Separate MVP/prototype gates.
- D-128 — Codex milestone designs, bounded prompts, verification, documentation and acceptance.
- D-129 — Automated testing, versioned contracts, durable persistence, negative paths and controlled dependencies.
- D-130 — Bounded branches, reviewed integration and traceable release tags; no auto acceptance.
- D-131 — Authoritative docs, append-only decisions, traceability and accurate roadmap.
- D-132 — Protected labels, frozen evaluation, reproducibility and honest reporting.
- D-133 — HP Pavilion 16 GB staged operation and conditional inference/live execution.
- D-134 — Ideation concluded on approval; M0.1 documentation-only before feature work.

## 6. Requirements inventory

The following inventory contains confirmed identifier and priority facts. Names in the later-stage capability column are confirmed summaries, not verbatim original specifications. Every original full-description field is SOURCE_TEXT_PENDING until original or explicitly approved replacement is obtained. Track status separately from source recovery. All implementation/verification/acceptance statuses NOT_STARTED.

| ID | Priority | Later-stage confirmed capability | Original description |
|---|---|---|---|
| FR-01 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-02 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-03 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-04 | P1 | Manual topology corrections | SOURCE_TEXT_PENDING |
| FR-05 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-06 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-07 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-08 | P1 | External alerts | SOURCE_TEXT_PENDING |
| FR-09 | P1 | Automated anomaly detection | SOURCE_TEXT_PENDING |
| FR-10 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-11 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-12 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-13 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-14 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-15 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-16 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-17 | P1 | Knowledge-driven prioritization | SOURCE_TEXT_PENDING |
| FR-18 | P2 | Scheduled experiment campaigns | SOURCE_TEXT_PENDING |
| FR-19 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-20 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-21 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-22 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-23 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-24 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-25 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-26 | P1 | Interactive investigation | SOURCE_TEXT_PENDING |
| FR-27 | P1 | Additional correlation | SOURCE_TEXT_PENDING |
| FR-28 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-29 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-30 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-31 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-32 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-33 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-34 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-35 | P2 | Cross-application experience transfer | SOURCE_TEXT_PENDING |
| FR-36 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-37 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-38 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-39 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-40 | P2 | Automated source-code patch generation | SOURCE_TEXT_PENDING |
| FR-41 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-42 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-43 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-44 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-45 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-46 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-47 | P1 | Operational dashboards | SOURCE_TEXT_PENDING |
| FR-48 | P1 | Advanced graph visualization | SOURCE_TEXT_PENDING |
| FR-49 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-50 | P1 | Report export | SOURCE_TEXT_PENDING |
| FR-51 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-52 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-53 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-54 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-55 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |
| FR-56 | P0 | Not individually recovered | SOURCE_TEXT_PENDING |

| ID | NFR category | Confirmed intent (summary; numerical targets pending) |
|---|---|---|
| NFR-01 | Modularity | Defined responsibilities/interfaces |
| NFR-02 | Extensibility | Adapter support |
| NFR-03 | Portability | Local deployment |
| NFR-04 | Reliability | Durable workflow state |
| NFR-05 | Recoverability | Safe recovery/termination |
| NFR-06 | Security | Authentication, authorization, least privilege |
| NFR-07 | Safety | Policies cannot be bypassed |
| NFR-08 | Auditability | Traceable approvals/actions/provenance |
| NFR-09 | Explainability | Evidence and uncertainty |
| NFR-10 | Reproducibility | Retained experiment context |
| NFR-11 | Performance | Measurable latency and resources |
| NFR-12 | Scalability | Bounded concurrent workloads |
| NFR-13 | Privacy | Filter sensitive telemetry |
| NFR-14 | Observability | SENTINEL's own logs/metrics/traces |
| NFR-15 | Maintainability | Tests/docs/CI |
| NFR-16 | Cost control | Configurable budgets |
| NFR-17 | Data isolation | Application/environment scoping; tested multi-application isolation |
| NFR-18 | Knowledge integrity | Provenance/revisions; mature lifecycle |

Traceability fields: stable requirement ID, source status, original approved text, priority, controlling decision IDs, responsible domain, planned milestone (unresolved until source reconciliation for missing original text), acceptance criteria, verification artifacts, implementation/verification/acceptance status, applicable QF/FC constraints. No individual P0 mapping where source unavailable. Preserve group capability mapping: foundations P1; context/evidence P2; controlled experiment P3; REG/reasoning/bidirectional/remediation P4; evaluation P5; nine P1 expansion P6.

## 7. Approved roadmap (seven phases, 30 primary milestones)

Every milestone is PLANNED (M0.1 design specified; none accepted). Bounded sub-milestones do not increase primary count.

| Phase | ID | Deliverable / acceptance focus |
|---|---|---|
| P0 Foundation | M0.1 | Documentation/repository baseline, preserved decisions, exact catalogue and traceability, roadmap. A docs-only provisional baseline; B original source reconciliation and audit. |
| P0 | M0.2 | Hardware/compatibility inventory; verify resources and virtualization, candidates, profiles |
| P0 | M0.3 | Core technology proofs: Java, Python, React, PostgreSQL, provider |
| P0 | M0.4 | Critical feasibility spikes, initial REG, identity, telemetry, replay, isolation/research separation; assign blockers |
| P1 Control Plane | M1.1 | Modular skeleton/versioned contracts, independent build/start |
| P1 | M1.2 | PostgreSQL migrations, restricted credentials, durable operations and identity |
| P1 | M1.3 | Identity/scoped authorization/audit, denial tests |
| P1 | M1.4 | Functional authenticated workspace shell and operation status |
| P2 System intelligence | M2.1 | Registry, environment/versioned topology |
| P2 | M2.2 | Scoped metrics/logs/traces and provenance/artifacts |
| P2 | M2.3 | Healthy baselines, frozen replay semantics |
| P2 | M2.4 | Manual incident, bounded typed diagnostics, initial deterministic/memory-free methods |
| P3 Experiment orchestration | M3.1 | Plan revision, validation, approval and stable identities |
| P3 | M3.2 | Deterministic executor simulation, unauthorized denials, abort/cleanup state |
| P3 | M3.3 | Isolated lab/Chaos Mesh adapters; gated QF-07/08 prior to live activation |
| P3 | M3.4 | Verified capture/controls/cleanup/recovery and evidence |
| P4 REG/AI | M4.1 | 8-part experience/relations/provenance/review/supersession |
| P4 | M4.2 | Hybrid retrieval and equivalent flat matched access |
| P4 | M4.3 | Applicability/negative transfer/contradictions |
| P4 | M4.4 | Competing predictions, current evidence and abstention |
| P4 | M4.5 | Bidirectional complete workflow, engineer-owned remediation/validation |
| P5 Research/MVP | M5.1 | Evaluator, B0–B7/S1, protected labels, scoring/leakage |
| P5 | M5.2 | Qualified dataset acquisition/challenges, verified truth, exclusions |
| P5 | M5.3 | Independent pilot, model/config/partition/protocol freeze and sample size |
| P5 | M5.4 | Held-out/reverse transfer comparison, honest outcomes, artifacts |
| P5 | M5.5 | Research MVP acceptance: all 44 P0, one testbed, bidirectional, matched valid evaluation, safety |
| P6 Prototype | M6.1 | FR-04/08/09 corrections/alerts/anomaly |
| P6 | M6.2 | FR-17/26/27 priorities/interactive/correlation |
| P6 | M6.3 | FR-47/48/50 dashboards/graph/export |
| P6 | M6.4 | Independent second app, full P0/P1 acceptance, operational/NFR hardening |

Effort estimates (provisional, not promises): MVP 475–775 active hours; prototype cumulative 655–1,095 hours, excluding unattended batch runtime and estimates subject to qualification. No arbitrary calendar deadlines.

## 8. Qualification and open constraints

| Qualification | Milestone | Required proof |
|---|---|---|
| QF-01 | M0.2 | Hardware/virtualization/tools inventory |
| QF-02 | M0.3/M1.1 | Compatible core startup and build |
| QF-03 | M0.3/M5.3 | Structured reasoning quality, runtime/memory, frozen qualified model |
| QF-04 | M0.4/M4.1 | Typed REG, embedding and provenance integrity |
| QF-05 | M0.4/M1.3 | Scoped identity/access and denials |
| QF-06 | M0.4/M2.2 | Scoped reproducible metrics/logs/traces |
| QF-07 | M3.3 | Dedicated isolated lab and independently restricted execution |
| QF-08 | M3.3 | Each approved fault family bounded applied/effect/cleanup; live disabled until qualified |
| QF-09 | M1.2/M3.4 | Duplicate/restart/reconciliation safety |
| QF-10 | M2.3 | Frozen evidence replay integrity |
| QF-11 | M5.1 | Protected evaluator/scoring and leakage tests |
| QF-12 | M0.2/M5.3 | Measured model/workload/disk/time/cost and evaluation feasibility |

All NOT_TESTED; basic hardware only received. Initial spikes do not replace integrated verification. QF statuses pass/conditional pass/fail/not tested, evidence and operating limits required.

- FC-001 actual workstation inventory (partial, virtualization and measurement pending).
- FC-002 model throughput/memory (pending).
- FC-003 safe local fault execution (mandatory before any live operation).
- FC-004 qualified testbed prior to live acquisition.
- FC-005 compatible dependency versions before related foundations.
- FC-006 storage/telemetry consumption before full acquisition.
- FC-007 pilot-informed sample size before held-out.
- FC-008 optional budget before paid activation (not approved).
- FC-009 additional related work before novelty/publication (RV-001 targeted review done).
- FC-010 sustainable weekly development capacity (pending).
- FC-011 redistribution/licensing conditions prior to public release.
- DOC-001 original full requirement definitions and individual traceability (blocks M0.1 acceptance and subsequent feature implementation).

## 9. Repository and documentation strategy

Independent monorepo planned, no claim it already exists. Confirm actual root first. Future layout: apps/web; services/control-plane,intelligence-runtime,fault-executor; research/evaluator,protocols,scenario-catalog,dataset-manifests,baseline-configurations,evaluation-rubrics,analysis,results; contracts/openapi,schemas,examples; infrastructure/compose,kubernetes,identity,observability,lab; integrations/aegis,online-boutique; tests/contract,integration,end-to-end,security,safety; scripts/setup,qualification,verification,research; docs/traceability; .github/workflows. Document future tree only, don't scaffold it at M0.1. No credentials/labels/raw telemetry/model weights in Git.

Authoritative docs:
- README.md: purpose and truthful current status, documentation links, no fabricated run instructions.
- PROJECT_SPEC.md: users, objectives, scope, exclusions, release gates and constraints.
- ARCHITECTURE.md: component/domain boundaries, tech candidates, persistence, data/operation flows, trust boundaries and failure semantics.
- AGENTS.md: mandatory design-first bounded tasks, stop conditions, qualification gates and verification/reporting, no unilateral approvals or live execution.
- DECISIONS.md: append-only D001–D134 approved intent, preserve precise source text where available, no fictional dates or supersessions; maintain source provenance.
- ROADMAP.md: seven phases/30 milestones, status/dependency/acceptance, M0.1 A/B.
- docs/PRODUCT_REQUIREMENTS.md: 56/18 inventory, exact source descriptions where available, priority/exclusions, explicitly unresolved descriptions.
- docs/AI_STRATEGY.md: versions planned, reasoning/retrieval/evidence, model and budget freeze, AI security.
- docs/RESEARCH_PROTOCOL.md: RQs, methods, dataset design, blinding, endpoints, evaluation/acceptance, related work remaining.
- docs/SECURITY.md: threat model/authorization/exact-plan constraints/isolation/recovery, private labels and untrusted AI.
- docs/QUALIFICATION.md: hardware and QF/FC/DOC status, evidence fields, no pass claims.
- docs/traceability/REQUIREMENTS_MATRIX.md: one stable row per FR/NFR, pending source markers, confirmed priority, decisions, module/milestone only if grounded, verification/acceptance status.
- docs/traceability/M0.1_ACCEPTANCE.md: scope, checks, gaps, acceptance evidence; no acceptance issued by Codex.

One authoritative owner per type; cross-link instead of conflicting duplication. User approval/decisions override informal wording; conflicting documents stop for review. Stable IDs never renumbered; new decisions only approved by owner. Milestone flow PLANNED -> DESIGN_REVIEWED -> IMPLEMENTATION_APPROVED -> IN_PROGRESS -> VERIFIED -> ACCEPTANCE_REVIEW -> ACCEPTED, also BLOCKED/CHANGES_REQUESTED/DEFERRED. Bounded branches, review diff/verification before integration, no merge automatically. No build/test claims for documentation-only milestone. Future release tag proposals v0.1.0-foundation, v0.2.0-evidence, v0.3.0-closed-loop, v0.5.0-research-mvp, v1.0.0-prototype (not created).

M0.1-A acceptance review: correct independent root, only authorized Markdown and traceability artifacts, preserve existing files/changes, 134 identities, 74 unique requirement IDs and correct dispositions, 30 milestones, 12 QF, 11 FC, DOC-001, explicit no implementation/qualification, internal references, no fake source text. M0.1-B acceptance: obtain original source or explicitly approved reconciliation, map every requirement to owning milestone and measurable acceptance, document conflicts and owner-approved resolutions; run final cross-doc checks; DOC-001 closes only with review. Parent M0.1 accepted only after A/B owner review; no M0.2 in same task or M1 feature work.

End of handoff.
