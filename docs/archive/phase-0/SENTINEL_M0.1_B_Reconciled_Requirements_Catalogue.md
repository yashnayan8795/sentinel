# SENTINEL — Reconciled requirements catalogue (Option B)

**Document revision:** 0.1-review | **Prepared:** 27 December 2026 | **Owner/reviewer:** Yash Nayan  
**Disposition:** Option B authorized; replacement catalogue submitted for explicit owner review.  
**Source:** SENTINEL_M0.1_Approved_Baseline.md, 26 December 2026 (sections 1–9, including D-001–D-134); SENTINEL_M0.1_A_Codex_Prompt.md (M0.1-A boundary). The prior conversation context reports M0.1-A owner approval; repository artifacts and verification are not available in this workspace for independent confirmation.  
**DOC-001:** OPEN pending approval of this exact replacement and final M0.1-B documentation audit. **M0.1 remains NOT ACCEPTED.**

## 1. Reconciliation authority and review rules

The owner approved Option B: prepare an explicitly reconciled replacement, not a claim of recovered Stage 3/5 wording. The baseline confirms all 56 FR identities and priorities, 12 later-confirmed FR capability names and all 18 NFR categories. Original full text is unavailable; archive the old pending markers as source provenance. This draft proposes the 44 individual P0 ID-to-capability bindings, expands the 12 confirmed P1/P2 labels and 18 NFR categories into testable requirements, and proposes acceptance/evidence and milestone mappings. These are **not newly approved decisions**, exact original statements, measured targets, or evidence of implementation. Owner review of this exact text is necessary before incorporation; any discovered original or approval conflict must be escalated, not silently overwritten.

| Inventory | Count | Binding |
|---|---:|---|
| Functional P0 | 44 | Release A and B; simplest complete form |
| Functional P1 | 9 | Release B after core workflow |
| Functional P2 | 3 | Deferred from both releases |
| Non-functional | 18 | Mandatory progressive qualification, not a new FR priority |
| Total requirements | 74 | Stable IDs; no additions/deletions/renumbering |
| Approved decisions | 134 | Retained, not superseded |

P1: FR-04, FR-08, FR-09, FR-17, FR-26, FR-27, FR-47, FR-48, FR-50. P2: FR-18, FR-35, FR-40. P0 is the exact complement in FR-01–FR-56. Priority labels are distinct from roadmap phase labels P0–P6.

### Record semantics

Each entry is a normative proposed replacement (read “shall” before the requirement verb), with primary owning domain/milestone, direct controlling decision links, applicable qualification and feasibility constraints, and observable acceptance check. Domain is a logical owning responsibility, not a separate service or final Java package; workspace is the React workspace with Control Plane authorization. Primary milestones are completion/verification targets unless explicitly a progressive NFR initial qualification; prerequisites may begin earlier. NFRs apply throughout and are rechecked at applicable milestones and M5.5/M6.4. Deferred means no scheduled owning milestone; any later activation needs a separate approved decision. QF links are prerequisites to reliance, not automatic passes or blanket requirements to execute live during earlier simulation milestones. FC links indicate relevant review constraints, not claim of closure.

All entries: original full text = SOURCE_TEXT_PENDING (not recovered); replacement status = PROPOSED_FOR_OWNER_REVIEW; implementation = NOT_STARTED; verification = NOT_STARTED; acceptance = NOT_STARTED (P2 implementation disposition DEFERRED). Verification artifacts = PLANNED, not generated: record the indicated checks and attach actual artifact IDs/paths, hashes/config where applicable, pass/fail, date, actor, and limitations at owning milestone. All entries inherit §4–6 constraints and applicable gates; direct references are not exhaustive. DOC-001 remains global. No quantitative thresholds other than preserved planning assumptions; owner approves measured targets before qualification or held-out freeze.

## 2. Functional requirements (56)

| ID | Priority | Source binding | Capability | Owning domain | Primary milestone | Direct decisions | QF | FC | Proposed requirement | Planned acceptance evidence / check |
|---|---|---|---|---|---|---|---|---|---|---|
| FR-01 | P0 | PROPOSED_MAPPING | Application registry | applications | M2.1 | D-015, D-019, D-055, D-059, D-067 | QF-05 | FC-005 | Register independently developed applications and environments with stable identifiers, ownership and scoped access. | Create two scoped fixture applications/environments; authorized retrieval succeeds, duplicate identity and cross-scope access are rejected. |
| FR-02 | P0 | PROPOSED_MAPPING | Versioned system context | applications | M2.1 | D-019, D-028, D-030, D-059, D-061 | QF-04, QF-05 | FC-005 | Record immutable revisions of application versions, configuration and workload context with provenance. | Retrieve two revisions and prove an investigation remains bound to its original context after revision. |
| FR-03 | P0 | PROPOSED_MAPPING | Topology and dependency discovery | topology | M2.1 | D-019, D-029, D-030, D-064 | QF-06 | FC-005, FC-006 | Build versioned service/dependency topology from authorized sources, distinguishing unknown edges from observed relationships. | Fixture topology contains known edges and evidence references; missing or conflicting observations remain explicit. |
| FR-04 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Manual topology corrections | topology | M6.1 | D-019, D-023, D-043, D-053 | QF-05 | FC-005 | Allow authorized engineers to propose and record provenance-bearing topology corrections without overwriting historical revisions. | Correct a fixture edge; retain original, author, reason and revision; deny unauthorized corrections. |
| FR-05 | P0 | PROPOSED_MAPPING | Scoped telemetry collection | observability | M2.2 | D-010, D-064, D-067, D-080 | QF-05, QF-06 | FC-005, FC-006 | Access scoped metrics, logs and traces through typed adapters; explicitly represent unavailable evidence. | Collect each signal from a fixture scope; reject cross-environment query and record missing signal. |
| FR-06 | P0 | PROPOSED_MAPPING | Evidence capture and provenance | evidence | M2.2 | D-020, D-029, D-061, D-064 | QF-06, QF-10 | FC-005, FC-006 | Capture current timestamped evidence with identity, source, scope and immutable artifact references. | Verify hashes and source links for a captured metric/log/trace; detect corrupt or missing artifact. |
| FR-07 | P0 | PROPOSED_MAPPING | Healthy reference and replay | evidence | M2.3 | D-028, D-061, D-093, D-094, D-103, D-107 | QF-10 | FC-006 | Record healthy context and freeze reproducible evidence for scoped replay without live side effects. | Same frozen fixture and tool request resolve to equivalent evidence; altered artifact fails integrity check; replay cannot invoke live executor. |
| FR-08 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | External alerts | observability | M6.1 | D-043, D-046, D-053, D-064 | QF-05, QF-06 | FC-005, FC-006 | Accept authorized external alerts as scoped incident signals, not proof of cause. | Ingest a valid alert with provenance; invalid or out-of-scope alert denied, duplicate handled without duplicate incident. |
| FR-09 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Automated anomaly detection | observability | M6.1 | D-043, D-046, D-081 | QF-06, QF-12 | FC-001, FC-002, FC-005, FC-006, FC-007, FC-008, FC-010 | Identify anomalous signal patterns using qualified interpretable methods; expose uncertainty and do not authorize experiments. | On labeled validation fixtures record detections, false alarms and limitations; no execution action is produced. |
| FR-10 | P0 | PROPOSED_MAPPING | Manual incident initiation | investigations | M2.4 | D-020, D-046, D-063, D-067 | QF-05, QF-09 | FC-005 | Start investigation manually against a specific context, with durable identity and initial symptoms. | Create/retrieve incident after restart; repeated request is stable; unauthorized initiation denied. |
| FR-11 | P0 | PROPOSED_MAPPING | Bounded diagnostic evidence acquisition | investigations | M2.4 | D-020, D-062, D-064, D-071, D-080, D-083, D-084 | QF-05, QF-06 | FC-005, FC-006 | Expose only typed, budgeted, scoped diagnostic operations to obtain current evidence. | Allowed fixture tools return evidence; arbitrary shell/SQL/URL, wrong scope and budget-exhausted requests fail closed. |
| FR-12 | P0 | PROPOSED_MAPPING | Initial diagnostic hypotheses | investigations | M2.4 | D-009, D-020, D-029, D-071, D-075, D-081 | QF-03, QF-06 | FC-002, FC-005, FC-006, FC-008 | Generate initial competing candidate explanations from current observations and deterministic/statistical diagnostics, separating hypothesis from fact. | Fixture returns structured alternative hypotheses with evidence links and uncertainty; malformed or fabricated references rejected. |
| FR-13 | P0 | PROPOSED_MAPPING | Experiment intent and plan revision | experiments | M3.1 | D-021, D-034, D-045, D-062, D-063 | QF-09 | FC-005 | Create a versioned plan identifying diagnostic question, target, environment, family, bounds, expected effect and cleanup. | Plan revisions are immutable and independently traceable; missing scope/cleanup or unsupported family cannot validate. |
| FR-14 | P0 | PROPOSED_MAPPING | Experiment policy validation | governance | M3.1 | D-003, D-021, D-045, D-050, D-065, D-066 | QF-05, QF-07, QF-08 | FC-003, FC-004, FC-005 | Validate allowed family, environment, scope, bounds and safety policy independently of the model. | Reject prohibited family, excessive bounds, wrong environment and unqualified live operation; valid simulation remains explicitly simulation. |
| FR-15 | P0 | PROPOSED_MAPPING | Exact-plan approval | governance | M3.1 | D-003, D-021, D-063, D-066, D-067 | QF-05, QF-09 | FC-005 | Require authorized human approval bound to exact revision, target, environment, limits, validity and identity. | Approval binds all fields; changed/replayed/expired grant cannot start an unauthorized action; record decision and actor. |
| FR-16 | P0 | PROPOSED_MAPPING | Follow-up experiment proposal | experiments | M4.5 | D-008, D-034, D-035, D-081, D-100, D-104 | QF-04, QF-07, QF-08 | FC-003, FC-004, FC-005 | Propose deterministic eligible experiments from unresolved diagnostic questions; expose rationale and require new exact-plan approval. | Given unresolved hypotheses, generate eligible discriminating proposal or explicit no-option; no live action without approval. |
| FR-17 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Knowledge-driven prioritization | experiments | M6.2 | D-035, D-043, D-081, D-100 | QF-04, QF-12 | FC-001, FC-002, FC-005, FC-006, FC-007, FC-008, FC-010 | Rank eligible candidate experiments using reviewed compatible knowledge and interpretable rationale; preserve policy filtering. | Known compatible/stale cases produce explainable ranking; ineligible candidates excluded; no execution without approval. |
| FR-18 | P2 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Scheduled experiment campaigns | experiments | DEFERRED | D-044, D-054, D-066 | QF-07, QF-08 | FC-003, FC-004 | Deferred capability: policy-compliant scheduled campaigns, with exact-plan approval and independent safety checks for execution. | Future review only: schedule cannot bypass grants or bounds; no Release A/B implementation or acceptance claim. |
| FR-19 | P0 | PROPOSED_MAPPING | Deterministic execution boundary | experiments | M3.2 | D-021, D-050, D-055, D-063, D-066, D-080 | QF-07, QF-09 | FC-003, FC-004, FC-005 | Dispatch only validated approved typed requests to a deterministic isolated executor; simulation has no live privileges. | Simulation tests reject missing/changed grant and duplicate operation; process cannot execute live intervention. |
| FR-20 | P0 | PROPOSED_MAPPING | Qualified live fault adapter | experiments | M3.3 | D-045, D-065, D-066, D-069, D-108, D-118 | QF-07, QF-08 | FC-003, FC-004 | Enable live adapter only in independently isolated qualified lab for approved bounded latency, unavailability and resource saturation families. | Per-family QF proof of applied effect, enforced bounds and cleanup plus isolation denial tests; unqualified families disabled. |
| FR-21 | P0 | PROPOSED_MAPPING | Experiment lifecycle and reconciliation | experiments | M3.2 | D-021, D-050, D-063, D-066 | QF-09 | FC-005 | Persist execution, expiry, abort, failure, unknown and reconciliation states using stable identities, leases/fencing and bounded retries. | Restart and duplicate delivery tests retain truthful state; stale worker cannot transition; external ambiguity never fabricated success. |
| FR-22 | P0 | PROPOSED_MAPPING | Abort, cleanup and quarantine | experiments | M3.4 | D-021, D-050, D-063, D-065, D-108 | QF-07, QF-08, QF-09 | FC-003, FC-004, FC-005 | Keep abort and cleanup available after expiry; verify restoration, quarantine unresolved environments and block new live operation. | Inject simulated cleanup failure and show quarantine; qualified live test demonstrates bounded recovery and recorded outcome. |
| FR-23 | P0 | PROPOSED_MAPPING | Effect and recovery verification | verification | M3.4 | D-028, D-029, D-061, D-091, D-103 | QF-06, QF-08, QF-10 | FC-003, FC-004, FC-005, FC-006 | Compare baseline, observed intervention effect, control/recovery as needed, and record verified outcome or unknown. | Injection acknowledgment alone does not qualify effect; evidence-based control/recovery fixture produces verified or unknown outcome. |
| FR-24 | P0 | PROPOSED_MAPPING | Experiment evidence record | evidence | M3.4 | D-023, D-028, D-061, D-091, D-103, D-113 | QF-04, QF-10 | FC-005, FC-006 | Record plan, actual action, context, observations, verification and provenance as immutable referenced evidence. | Reconstruct complete experiment from manifest and hashes; missing evidence prevents promotion as verified. |
| FR-25 | P0 | PROPOSED_MAPPING | Evidence-grounded investigation | investigations | M4.4 | D-012, D-020, D-031, D-075, D-079, D-084 | QF-03, QF-06 | FC-002, FC-005, FC-006, FC-008 | Assess competing mechanisms using current scoped evidence, distinguishing observation, historical suggestion, prediction and verified finding. | Challenge with plausible stale history and contradictory current evidence; output links claims to current evidence and does not treat historical report as proof. |
| FR-26 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Interactive investigation | investigations | M6.2 | D-020, D-043, D-053, D-071, D-080, D-083 | QF-03, QF-05 | FC-002, FC-005, FC-008 | Support engineer-led scoped follow-up questions and evidence exploration within bounded investigation workflow. | Authorized follow-up links to original context; limits enforced; actions recorded; no direct privileged execution. |
| FR-27 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Additional correlation | observability | M6.2 | D-009, D-043, D-064, D-081 | QF-06, QF-12 | FC-001, FC-002, FC-005, FC-006, FC-007, FC-008, FC-010 | Extend interpretable correlation across scoped telemetry or dependency signals without representing association as causation. | Fixture shows signal associations and their limitations, checks scope and preserves underlying references. |
| FR-28 | P0 | PROPOSED_MAPPING | Structured REG experiences | knowledge | M4.1 | D-007, D-023, D-028, D-029, D-060, D-082 | QF-04 | FC-005 | Store versioned experience e=(C,I,B,O,H,V,P,A) with typed relations and scoped provenance. | Persist all eight fields and relations; reject invalid references and differentiation violations. |
| FR-29 | P0 | PROPOSED_MAPPING | Knowledge lifecycle and review | knowledge | M4.1 | D-023, D-032, D-082 | QF-04, QF-05 | FC-005 | Track independent source, verification and lifecycle states; retain reviewed promotion, contradictions and supersession. | Unreviewed experience cannot become trusted automatically; superseded and contradictory revisions remain retrievable with provenance. |
| FR-30 | P0 | PROPOSED_MAPPING | Hybrid experience retrieval | knowledge | M4.2 | D-037, D-060, D-074, D-077, D-078, D-096 | QF-03, QF-04 | FC-002, FC-005, FC-008 | Support versioned semantic, structured and bounded graph retrieval with provenance and matched flat access. | Fixture returns ranked provenance-bearing results; flat variant has equivalent information without graph traversal; embedding changes require controlled reindex. |
| FR-31 | P0 | PROPOSED_MAPPING | Diagnostic applicability | knowledge | M4.3 | D-012, D-030, D-033, D-078, D-099 | QF-04 | FC-005 | Gate transfer using version, topology, configuration, workload and evidence compatibility; expose hard incompatibility and coverage. | Incompatible history excluded or flagged as not applicable; ranking/coverage rationale visible with competing alternatives. |
| FR-32 | P0 | PROPOSED_MAPPING | Contrastive prediction testing | verification | M4.4 | D-031, D-075, D-079, D-097 | QF-03, QF-06 | FC-002, FC-005, FC-006, FC-008 | Generate measurable distinguishable predictions and evaluate them as supported, contradicted, unknown or inapplicable using current evidence. | Fixture with missing and contradictory evidence yields correct predicate states without treating unknown as support. |
| FR-33 | P0 | PROPOSED_MAPPING | Diagnostic conclusion and abstention | investigations | M4.4 | D-012, D-020, D-031, D-036, D-075, D-079, D-098 | QF-03, QF-06 | FC-002, FC-005, FC-006, FC-008 | Produce a structured conclusion only with sufficient current evidence, otherwise abstain; retain uncertainty and alternatives for review. | Supported fixture conclusion has required evidence; insufficient or conflicting evidence produces calibrated abstention/uncertainty; malformed references denied. |
| FR-34 | P0 | PROPOSED_MAPPING | Bidirectional learning loop | knowledge | M4.5 | D-004, D-008, D-034, D-051, D-082, D-100, D-104 | QF-04, QF-07, QF-08, QF-10 | FC-003, FC-004, FC-005, FC-006 | Convert verified experiments into reviewed experience; derive incident follow-up plans and re-evaluate using newly verified evidence. | Trace a complete experiment-to-incident and incident-to-experiment loop, with approval and review at both execution and knowledge gates. |
| FR-35 | P2 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Cross-application experience transfer | knowledge | DEFERRED | D-038, D-044, D-054, D-067 | QF-04, QF-05 | FC-005 | Deferred capability: transfer reviewed knowledge across applications only with explicit authorization and validated compatibility. | Future review: demonstrate no cross-scope disclosure and measure transfer applicability; two-app prototype replication is not cross-app transfer. |
| FR-36 | P0 | PROPOSED_MAPPING | Remediation recommendation | remediation | M4.5 | D-003, D-022, D-075, D-080, D-084 | QF-03, QF-05 | FC-002, FC-005, FC-008 | Suggest evidence-linked engineer-owned remediation options with risks, assumptions and validation plan; no code modification by AI. | Recommendation references findings and includes test/rollback considerations; runtime cannot alter application source or operational state. |
| FR-37 | P0 | PROPOSED_MAPPING | Remediation validation | remediation | M4.5 | D-021, D-022, D-034, D-051, D-066 | QF-07, QF-08, QF-10 | FC-003, FC-004, FC-006 | Record engineer-applied change context and assess before/after evidence; follow-up intervention needs separate exact approval. | Track revision and comparative validation with uncertainty; unresolved regression recorded; no autonomous patch/rollback. |
| FR-38 | P0 | PROPOSED_MAPPING | Identity and authentication | governance | M1.3 | D-055, D-067, D-084 | QF-05 | FC-005 | Authenticate identities via qualified OIDC integration and bind actions to authenticated actor. | Valid token accepted; missing, expired or invalid token denied; actor derived from authenticated principal, not model text. |
| FR-39 | P0 | PROPOSED_MAPPING | Scoped authorization and audit | governance | M1.3 | D-021, D-023, D-050, D-066, D-067, D-080, D-084 | QF-05 | FC-005 | Enforce application/environment access and least privilege on every authoritative operation; retain actor, action, decision and evidence trail. | Positive/negative role and scope matrix; denied access recorded; cannot access another application's data using guessed IDs. |
| FR-40 | P2 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Automated source-code patch generation | remediation | DEFERRED | D-022, D-044, D-054, D-080 | QF-05 | FC-005 | Deferred capability: generating candidate source patches would require separate approval; engineer owns edits and validation. | Future review only: no autonomous application or deployment; no patch generation in Release A/B. |
| FR-41 | P0 | PROPOSED_MAPPING | Durable asynchronous operations | platform | M1.2 | D-059, D-062, D-063, D-112, D-129 | QF-09 | FC-005, FC-010 | Expose versioned operation identity/status and durable lifecycle using PostgreSQL, stable identities, fenced claims and bounded retries. | Restart/retry/duplicate and stale-lease tests preserve operation outcome and status; do not claim exactly-once external effect. |
| FR-42 | P0 | PROPOSED_MAPPING | Contract and adapter boundaries | platform | M1.1 | D-055, D-057, D-058, D-062, D-070, D-129 | QF-02 | FC-005, FC-010 | Provide modular Control Plane with explicit versioned typed service interfaces, independent runtime boundaries and contract validation. | Independent build/start of relevant skeletons; contract examples validate and incompatible input rejected; no cyclic ownership or model executor privilege. |
| FR-43 | P0 | PROPOSED_MAPPING | Research method execution | research | M5.1 | D-037, D-049, D-056, D-086, D-095, D-096, D-097 | QF-03, QF-11 | FC-002, FC-004, FC-005, FC-006, FC-007, FC-008, FC-009, FC-011 | Run B0–B7 and S1 under documented comparable settings, common current evidence and safety; retain intentional differences. | Fixture manifest includes all methods, matched settings and equivalent B5 information; B6/B7 change only designated research components. |
| FR-44 | P0 | PROPOSED_MAPPING | Protected dataset and ground truth | research | M5.2 | D-056, D-088, D-090, D-091, D-092, D-093, D-094, D-103 | QF-08, QF-10, QF-11 | FC-003, FC-004, FC-006, FC-007, FC-009, FC-011 | Capture qualified incidents and independently verified causal/evidence labels; group/time partitions, QC and leakage protection. | Manifest tracks independent case lineage, verified effect, exclusion reasons and protected labels; agent-visible surfaces pass leakage tests. |
| FR-45 | P0 | PROPOSED_MAPPING | Independent evaluation and scoring | research | M5.1 | D-036, D-056, D-087, D-091, D-092, D-098, D-099, D-101 | QF-11 | FC-004, FC-006, FC-007, FC-009, FC-011 | Score EG-Acc against protected truth via predefined blinded rubric with eligible denominator and secondary transfer/efficiency metrics. | Known correct/unsupported/wrong/abstention/failure fixtures score as specified; comparator-zero loss undefined; independent review path documented. |
| FR-46 | P0 | PROPOSED_MAPPING | Research design freeze and audit | research | M5.3 | D-039, D-040, D-085, D-086, D-093, D-094, D-101, D-102, D-103, D-112 | QF-03, QF-11, QF-12 | FC-001, FC-002, FC-004, FC-005, FC-006, FC-007, FC-008, FC-009, FC-010, FC-011 | Use independent pilot to qualify model/budgets/sizing, predeclare paired/group-aware analysis and freeze configuration before held-out. | Versioned protocol and hashes identify partitions, budgets/model, power assumptions and scoring; frozen artifacts reject silent mutation; no fabricated sample size. |
| FR-47 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Operational dashboards | workspace | M6.3 | D-017, D-043, D-047, D-053, D-064 | QF-05, QF-06 | FC-005, FC-006 | Provide scoped operational summaries of incidents, experiments and outcomes with provenance and status. | Dashboard reflects authoritative states, handles empty/unknown, and denies cross-scope data. |
| FR-48 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Advanced graph visualization | workspace | M6.3 | D-007, D-023, D-043, D-053, D-060 | QF-04, QF-05 | FC-005 | Render authorized REG relationships, versions and contradictions with evidence drill-down. | Fixture graph distinguishes relation/source/lifecycle states; hidden scope stays hidden; no implied causal proof. |
| FR-49 | P0 | PROPOSED_MAPPING | Authenticated engineering workspace | workspace | M1.4 | D-016, D-017, D-024, D-047, D-055, D-067 | QF-02, QF-05 | FC-005 | Provide usable authenticated web shell for applications, context and asynchronous operation status; expand workflow views alongside owning milestones. | Sign in, select authorized fixture scope and view true status/denials; minimal workflow navigation works without chatbot dependence. |
| FR-50 | P1 | CONFIRMED_CAPABILITY / PROPOSED_TEXT | Report export | workspace | M6.3 | D-024, D-043, D-053, D-103, D-113 | QF-05, QF-11 | FC-005, FC-006 | Export authorized investigation/experiment/research reports with provenance, uncertainty and redaction; exclude protected labels from agent-facing export. | Export fixture matches stored evidence and excludes unauthorized data; retain version and report scope. |
| FR-51 | P0 | PROPOSED_MAPPING | Research workspace and artifacts | research | M5.1 | D-024, D-056, D-061, D-092, D-103, D-113 | QF-10, QF-11 | FC-004, FC-006, FC-007, FC-009, FC-011 | Expose authorized research manifests, run status and evidence/analysis artifacts separately from protected ground truth. | Research users see scoped manifest/provenance; operational/agent identities denied protected artifacts; hash validation succeeds. |
| FR-52 | P0 | PROPOSED_MAPPING | Operational budget and model controls | platform | M2.4 | D-068, D-071, D-072, D-073, D-075, D-076, D-083, D-084, D-085, D-110, D-111, D-115 | QF-03, QF-12 | FC-001, FC-002, FC-005, FC-006, FC-007, FC-008, FC-010 | Apply versioned provider interfaces, typed validated outputs and externally enforced context/token/tool/deadline/concurrency budgets; no silent fallback or paid activation. | Fixture runtime enforces configured limits, records model/prompt settings and fails closed at deadline; unapproved provider unavailable. |
| FR-53 | P0 | PROPOSED_MAPPING | Reproducible held-out comparison | research | M5.4 | D-013, D-040, D-087, D-093, D-094, D-095, D-098, D-099, D-101, D-103, D-104, D-112, D-132 | QF-03, QF-10, QF-11, QF-12 | FC-001, FC-002, FC-004, FC-005, FC-006, FC-007, FC-008, FC-009, FC-010, FC-011 | Run frozen held-out paired comparison and report EG-Acc, transfer, uncertainty, costs and inferential limitations without tuning on test cases. | Produce traceable paired results, CIs/test per preregistered plan, separate no-fault/repeats, explicit missingness and honest inconclusive outcomes. |
| FR-54 | P0 | PROPOSED_MAPPING | Reverse-transfer evaluation | research | M5.4 | D-008, D-034, D-035, D-051, D-100, D-104 | QF-04, QF-10, QF-11, QF-12 | FC-001, FC-002, FC-004, FC-005, FC-006, FC-007, FC-008, FC-009, FC-010, FC-011 | Evaluate incident-driven experiment selection against static and random eligible alternatives where qualified; separate sequential episodes from frozen comparison. | Record equivalent starting knowledge and policy-compliant budgets for R0/R1/R2, fresh future incidents and workflow evidence; underpowered comparison transparently limited. |
| FR-55 | P0 | PROPOSED_MAPPING | Integrated reliability workflow handoff | workspace | M5.5 | D-025, D-041, D-042, D-048, D-050, D-051, D-052, D-104, D-119, D-127 | QF-05, QF-07, QF-08, QF-09, QF-10, QF-11 | FC-003, FC-004, FC-005, FC-006 | Present linked incident, experiment, approval, evidence, REG and remediation-validation records in a minimal end-to-end engineering workflow; surface unresolved safety or evidence state. | On one qualified independent testbed, an authorized engineer can follow both learning directions and inspect linked records and blocked/unknown states; no critical safety defect or unresolved uncontrolled cleanup. |
| FR-56 | P0 | PROPOSED_MAPPING | Reproducible run and recovery records | platform | M5.5 | D-005, D-006, D-041, D-050, D-052, D-069, D-103, D-105, D-113, D-114, D-115, D-116, D-119, D-120, D-125, D-128, D-129, D-131, D-133 | QF-01, QF-02, QF-07, QF-09, QF-12 | FC-001, FC-002, FC-003, FC-004, FC-005, FC-006, FC-007, FC-008, FC-010 | Retain scoped run manifests, operating profile, resource/budget limits, recovery and relevant qualification status for reproducible local operation. | Inspect a recorded run with profile, configuration and evidence pointers; restart/recover within qualified limits and retain truthful outcomes; unauthorized live and paid activation remain disabled. |

## 3. Non-functional requirements (18)

All original category names retained. The target milestone is initial ownership/evidence, not final maturity: applicable evidence must be rechecked at Release A, qualified applicable NFRs at Release B. Numeric limits and workload envelopes remain pending measured qualification; test outcomes below are qualitative invariants, not performance promises.

| ID | Priority | Source binding | Category | Owning domain | Initial milestone | Direct decisions | QF | FC | Proposed requirement | Planned acceptance evidence / check |
|---|---|---|---|---|---|---|---|---|---|---|
| NFR-01 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Modularity | platform | M1.1 | D-055, D-057, D-070, D-122 | QF-02 | FC-005, FC-010 | Separate domains and runtime ownership via explicit ports/adapters; logical modules are not automatic microservices. | Architecture and dependency review verifies boundaries, independent builds and no unauthorized cross-runtime state ownership. |
| NFR-02 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Extensibility | platform | M1.1 | D-010, D-057, D-062, D-064, D-065, D-068, D-070 | QF-02, QF-06 | FC-005, FC-006, FC-010 | Integrate observability, models, testbeds and execution through typed versioned adapter contracts. | Contract tests exercise fixture adapter substitution without changing domain policy; no new live family without approval. |
| NFR-03 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Portability | platform | M0.3 | D-005, D-058, D-069, D-105, D-106, D-108, D-117, D-133 | QF-01, QF-02, QF-07 | FC-001, FC-003, FC-004, FC-005, FC-010 | Support documented local-first deployment and staged operating profiles with qualified versions and isolation. | Qualified local startup evidence and reproducible configuration; separate lab only after isolation; no claim other hosts supported without proof. |
| NFR-04 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Reliability | platform | M1.2 | D-059, D-063, D-112, D-129 | QF-09 | FC-005, FC-010 | Durably persist workflow identity/state; handle restart, duplicate, bounded retry, fencing and reconciliation. | Crash/restart/duplicate/unknown outcome tests; stale workers rejected and no false success. |
| NFR-05 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Recoverability | experiments | M3.4 | D-021, D-050, D-063, D-065, D-108 | QF-07, QF-08, QF-09 | FC-003, FC-004, FC-005 | Support safe abort, cleanup, recovery, quarantine and reproducible restart procedures. | Simulated/qualified live failure cases verify cleanup or quarantine and no new execution in unsafe environment. |
| NFR-06 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Security | governance | M1.3 | D-003, D-055, D-056, D-066, D-067, D-080, D-084, D-092 | QF-05, QF-07, QF-11 | FC-003, FC-004, FC-005, FC-006 | Enforce identity, least privilege, scoped authorization, independent enforcement and credential isolation. | Negative authorization/prompt injection and credential boundary tests; executor and evaluator inaccessible to AI. |
| NFR-07 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Safety | governance | M3.3 | D-003, D-021, D-045, D-050, D-065, D-066, D-097, D-108 | QF-07, QF-08 | FC-003, FC-004 | Prevent unauthorized/unbounded interventions; require exact-plan grant and qualified lab, independent safety policy across all variants. | Denial tests for expired/modified/unapproved grants, wrong target and unqualified family; prove bounded effects and cleanup for live family. |
| NFR-08 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Auditability | governance | M1.3 | D-021, D-023, D-061, D-063, D-066, D-067, D-076, D-103 | QF-05, QF-09, QF-10 | FC-005, FC-006 | Retain attributable tamper-evident evidence references and durable decisions/actions/provenance. | Reconstruct actor, scope, revision, grant, action and outcome from records; detect artifact integrity failure. |
| NFR-09 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Explainability | investigations | M4.4 | D-012, D-020, D-029, D-031, D-078, D-079, D-098 | QF-03, QF-04 | FC-002, FC-005, FC-008 | Expose evidence, alternative explanations, applicability, uncertainty and abstention; do not equate history with causal proof. | Rubric checks claim-to-evidence links and explicit contradictory/unknown states. |
| NFR-10 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Reproducibility | research | M5.4 | D-013, D-061, D-076, D-085, D-086, D-093, D-094, D-101, D-103, D-132 | QF-10, QF-11 | FC-004, FC-006, FC-007, FC-009, FC-011 | Freeze reproducible experiment context, methods, configurations, datasets, scoring and analysis. | Replay reconstructs artifacts and recorded run parameters; hashes and independent reproduction evidence available; live validation separate. |
| NFR-11 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Performance | platform | M0.2 | D-083, D-105, D-106, D-110, D-111, D-114, D-118 | QF-01, QF-03, QF-12 | FC-001, FC-002, FC-005, FC-006, FC-007, FC-008, FC-010 | Measure latency, memory, CPU and storage in qualified profiles; targets set after pilot, not invented. | Record measured distributions/peak resources and limits; acceptance thresholds approved before reliance, verify again M5.3/M6.4. |
| NFR-12 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Scalability | platform | M5.3 | D-063, D-083, D-105, D-111, D-112, D-114 | QF-09, QF-12 | FC-001, FC-002, FC-005, FC-006, FC-007, FC-008, FC-010 | Bound concurrent workload, apply backpressure and resumable sequential evaluation on initial hardware. | Measured resource-constrained load, queue and recovery tests demonstrate configured limits; no unsupported throughput claim. |
| NFR-13 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Privacy | governance | M2.2 | D-056, D-061, D-067, D-084, D-092, D-113, D-116 | QF-05, QF-06, QF-11 | FC-005, FC-006 | Redact sensitive telemetry, restrict evidence and labels, exclude employer assets and prevent secrets in artifacts/Git. | Secret/redaction and cross-scope tests with synthetic fixtures; protected files absent from ordinary agent mounts and Git. |
| NFR-14 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Observability | platform | M1.2 | D-061, D-063, D-064, D-103 | QF-06, QF-09 | FC-005, FC-006, FC-010 | Expose SENTINEL's own scoped logs, metrics and traces for reliable diagnosis with correlation identities. | Fixture operation trace links workflow events, metrics and safe logs; failures observable without leaking protected data. |
| NFR-15 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Maintainability | platform | M1.1 | D-057, D-117, D-128, D-129, D-130, D-131 | QF-02 | FC-005, FC-010 | Maintain versioned contracts, automated tests, docs, dependency pinning and reviewed integration. | Build/contract/negative tests and reviewed changes; documentation and links current; no unapproved changes. |
| NFR-16 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Cost control | platform | M0.2 | D-005, D-083, D-102, D-105, D-115, D-120 | QF-01, QF-12 | FC-001, FC-002, FC-006, FC-007, FC-008, FC-010 | Target zero mandatory recurring cloud/API charges; enforce configurable budgets and prior paid-use approval. | Record actual measured resource/cost assumptions, enforce limits and reject unapproved paid provider; no claim total cost zero. |
| NFR-17 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Data isolation | governance | M1.3 | D-015, D-053, D-056, D-067, D-080, D-084, D-092, D-108 | QF-05, QF-07, QF-11 | FC-003, FC-004, FC-005, FC-006 | Isolate application/environment state, telemetry, credentials and evaluator labels; retain multi-app denial evidence. | Two scoped fixture applications pass read/write/tool/export denial matrix; independently developed second application replication verified M6.4. |
| NFR-18 | Mandatory; progressive | CONFIRMED_CATEGORY / PROPOSED_TEXT | Knowledge integrity | knowledge | M4.1 | D-023, D-028, D-029, D-030, D-032, D-060, D-061, D-074, D-082 | QF-04, QF-10 | FC-005, FC-006 | Maintain typed revisioned experiences, provenance, contradictions, applicability and reviewed lifecycle. | Integrity/reference checks, revision retention, controlled reindex, review and contradiction tests; no automatic trust escalation. |

## 4. Inherited binding constraints (approved baseline)

The following carry forward the baseline substance. They govern every relevant entry; individual row wording cannot weaken them.

### 4.1 Product specification

SENTINEL is an independent system-agnostic Intelligent Reliability Engineering Platform for SRE, backend and platform engineers. It provides a web engineering workspace for controlled reliability experiments, evidence-backed investigations, versioned reliability knowledge and closed-loop learning. AEGIS is a preferred independently developed testbed, not a dependency or a code source; qualify Online Boutique as fallback and use compatible public benchmarks for complementary evaluation. No employer assets, accounts or telemetry.

Main hypothesis: context-sensitive, intervention-grounded, contrastive reliability knowledge transfer improves evidence-grounded RCA over conventional experiment-report RAG, particularly with system evolution. Novelty is provisional; negative or inconclusive results are valid. Historical evidence proposes hypotheses, never automatically proves a current diagnosis.

Ten logical product modules: system discovery; observability; hypothesis intelligence; experiment orchestration; incident investigation; causal reasoning and verification; remediation and validation; REG (Reliability Experience Graph); governance/security; engineering workspace including research. Logical modules are not ten microservices.

Release A: Research MVP, all 44 P0 requirements in simplest complete forms, one qualified independent application, approved live and reverse-transfer workflow, protected and reproducible matched evaluation, critical governance/safety defects block acceptance. Release B: comprehensive production-oriented prototype, 44 P0 + 9 P1, two independently developed applications, qualified applicable NFRs, deployment/recovery documentation and independent replication. Not a certification for unrestricted production execution. P2 deferred: scheduled experiment campaigns, cross-application experience transfer, automated source-code patch generation. Engineer owns application code edits. No unrestricted autonomous remediation or unapproved fault families.

Initial interventions: targeted bounded network latency, service unavailability and resource saturation (initial CPU candidate). Manual incident initiation for MVP; alerts/detection in P1. Human approval of the exact plan is mandatory; configuration changes require new approval.

### 4.2 Architecture, security and data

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

### 4.3 AI and research strategy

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

### 4.4 Hardware and operating baseline

Verified screenshot: HP Pavilion 14-dv2xxx, Intel Core i5-1235U (10 cores/12 threads, 2P+8E; processor spec), 16 GB RAM (15.7 usable, 3200 MT/s), integrated Intel Iris Xe (128 MB reported dedicated graphics, shared memory possible), 477 GB reported storage, 150 GB used, 327 GB free at capture, Windows 11 Home Single Language 64-bit. No dedicated GPU assumed; actual virtualization, throughput, resource and isolation measurements outstanding. H1 resource-constrained development. 16 GB cannot be assumed adequate for the combined stack; operate development (core and fixtures), replay (model only with necessary components), capture (model inactive; qualified isolated lab), benchmark (resumable sequential), full integration only within measured headroom or additional approved resources. Never lower isolation to fit hardware. No forced upgrades, target zero mandatory recurring API/cloud charges, actual electricity/storage/compute costs not zero. Paid resources need explicit approval. Local machine constraints not measured qualification passes.

## 5. Approved roadmap (seven phases, 30 primary milestones)

Baseline roadmap preserved; M0.1-A approval reported in conversation, M0.1-B review draft only; verify actual status in repository. Parent M0.1 not accepted. Other milestones remain PLANNED unless owner-authorized evidence establishes otherwise. Bounded sub-milestones do not increase primary count.

| Phase | ID | Deliverable / acceptance focus |
|---|---|---|
| P0 Foundation | M0.1 | Documentation/repository baseline, preserved decisions, exact catalogue and traceability, roadmap. A docs-only provisional baseline; B original source or explicitly approved replacement reconciliation and audit. |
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
## 6. Qualification and open constraints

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
- DOC-001 original full requirements or explicitly owner-approved replacement and individual traceability; OPEN until owner approval and audited incorporation, blocking parent M0.1 acceptance and subsequent feature implementation.
## 7. Governance and documentation strategy

Independent monorepo planned, no claim it already exists. Confirm actual root first. Future layout: apps/web; services/control-plane,intelligence-runtime,fault-executor; research/evaluator,protocols,scenario-catalog,dataset-manifests,baseline-configurations,evaluation-rubrics,analysis,results; contracts/openapi,schemas,examples; infrastructure/compose,kubernetes,identity,observability,lab; integrations/aegis,online-boutique; tests/contract,integration,end-to-end,security,safety; scripts/setup,qualification,verification,research; docs/traceability; .github/workflows. Document future tree only, don't scaffold it at M0.1. No credentials/labels/raw telemetry/model weights in Git.

Authoritative docs:
- README.md: purpose and truthful current status, documentation links, no fabricated run instructions.
- PROJECT_SPEC.md: users, objectives, scope, exclusions, release gates and constraints.
- ARCHITECTURE.md: component/domain boundaries, tech candidates, persistence, data/operation flows, trust boundaries and failure semantics.
- AGENTS.md: mandatory design-first bounded tasks, stop conditions, qualification gates and verification/reporting, no unilateral approvals or live execution.
- DECISIONS.md: append-only D001–D134 approved intent, preserve precise source text where available, no fictional dates or supersessions; maintain source provenance.
- ROADMAP.md: seven phases/30 milestones, status/dependency/acceptance, M0.1 A/B.
- docs/PRODUCT_REQUIREMENTS.md: 56/18 inventory, approved replacement after explicit review (original wording remains unavailable), priority/exclusions, source provenance.
- docs/AI_STRATEGY.md: versions planned, reasoning/retrieval/evidence, model and budget freeze, AI security.
- docs/RESEARCH_PROTOCOL.md: RQs, methods, dataset design, blinding, endpoints, evaluation/acceptance, related work remaining.
- docs/SECURITY.md: threat model/authorization/exact-plan constraints/isolation/recovery, private labels and untrusted AI.
- docs/QUALIFICATION.md: hardware and QF/FC/DOC status, evidence fields, no pass claims.
- docs/traceability/REQUIREMENTS_MATRIX.md: one stable row per FR/NFR, original source status, owner-approved reconciled text, confirmed priority, decisions, owning domain/milestone, criteria and actual verification/acceptance status.
- docs/traceability/M0.1_ACCEPTANCE.md: scope, checks, gaps, acceptance evidence; no acceptance issued by Codex.

One authoritative owner per type; cross-link instead of conflicting duplication. User approval/decisions override informal wording; conflicting documents stop for review. Stable IDs never renumbered; new decisions only approved by owner. Milestone flow PLANNED -> DESIGN_REVIEWED -> IMPLEMENTATION_APPROVED -> IN_PROGRESS -> VERIFIED -> ACCEPTANCE_REVIEW -> ACCEPTED, also BLOCKED/CHANGES_REQUESTED/DEFERRED. Bounded branches, review diff/verification before integration, no merge automatically. No build/test claims for documentation-only milestone. Future release tag proposals v0.1.0-foundation, v0.2.0-evidence, v0.3.0-closed-loop, v0.5.0-research-mvp, v1.0.0-prototype (not created).

M0.1-A acceptance review: correct independent root, only authorized Markdown and traceability artifacts, preserve existing files/changes, 134 identities, 74 unique requirement IDs and correct dispositions, 30 milestones, 12 QF, 11 FC, DOC-001, explicit no implementation/qualification, internal references, no fake source text. M0.1-B acceptance: obtain original source or explicitly approved reconciliation, map every requirement to owning milestone and measurable acceptance, document conflicts and owner-approved resolutions; run final cross-doc checks; DOC-001 closes only with review. Parent M0.1 accepted only after A/B owner review; no M0.2 in same task or M1 feature work.

## 8. Decision coverage register

All 134 approved-intent transcriptions are reproduced below from the baseline, with review traceability. Direct row references identify where the decision is concretely elaborated; governing terms apply across the catalogue even when not repeated in each row. §4–7 preserve operational/research/architecture/qualification and process constraints. This index does not invent new approval dates, supersessions, or original quotations.

| Decision | Approved intent (compact transcription) | Direct requirements where applicable | Governing scope |
|---|---|---|---|
| D-001 | Primary objective: industry-grade product with research contribution. | Cross-cutting | Product/release charter |
| D-002 | AEGIS: independent platform using AEGIS as testbed. | Cross-cutting | Testbed independence and release gates |
| D-003 | Level of autonomy: human-approved execution. | FR-14, FR-15, FR-36, NFR-06, NFR-07 | §4–7; linked entries |
| D-004 | Primary research: closed-loop reliability knowledge transfer. | FR-34 | Research strategy |
| D-005 | Infrastructure: local-first with optional cloud and LLM APIs. | FR-56, NFR-03, NFR-16 | Local-first/cost |
| D-006 | Development ambition: comprehensive production-oriented prototype. | FR-56 | Release B charter |
| D-007 | REG central proposed research contribution. | FR-28, FR-48 | REG research charter |
| D-008 | Bidirectional experiment-to-incident and incident-to-experiment learning. | FR-16, FR-34, FR-54 | §4–7; linked entries |
| D-009 | Hybrid GenAI, deterministic algorithms, statistical ML and graph reasoning. | FR-12, FR-27 | AI architecture |
| D-010 | Integrate established observability and fault injection tools. | FR-05, NFR-02 | Adapter architecture |
| D-011 | Evaluate AEGIS alongside independent public applications/benchmarks. | Cross-cutting | Testbed selection |
| D-012 | Historical knowledge as hypotheses, not current root-cause proof. | FR-25, FR-31, FR-33, NFR-09 | §4–7; linked entries |
| D-013 | Blinded evaluation, comparable baselines, held-out failures, negative-transfer testing. | FR-53, NFR-10 | §4–7; linked entries |
| D-014 | Provisional novelty pending targeted literature validation. | Cross-cutting | Novelty gate |
| D-015 | System-agnostic reliability intelligence and orchestration. | FR-01, NFR-17 | §4–7; linked entries |
| D-016 | SREs, backend and platform engineers prioritized. | FR-49 | Target users |
| D-017 | Web engineering workspace, not chatbot-first. | FR-47, FR-49 | Web-first |
| D-018 | Ten logical product modules, no premature deployment boundaries. | Cross-cutting | Ten logical modules |
| D-019 | Versioned application/environment/architecture intelligence. | FR-01, FR-02, FR-03, FR-04 | §4–7; linked entries |
| D-020 | Evidence-backed investigation, contradiction, uncertainty and abstention. | FR-06, FR-10, FR-11, FR-12, FR-25, FR-26, FR-33, NFR-09 | §4–7; linked entries |
| D-021 | Policy validation, exact-plan approval, bounded execution, abort and cleanup. | FR-13, FR-14, FR-15, FR-19, FR-21, FR-22, FR-37, FR-39, NFR-05, NFR-07, NFR-08 | §4–7; linked entries |
| D-022 | Engineer-owned code changes with AI-assisted recommendations/validation. | FR-36, FR-37, FR-40 | §4–7; linked entries |
| D-023 | Durable provenance, applicability, review, contradiction and supersession. | FR-04, FR-24, FR-28, FR-29, FR-39, FR-48, NFR-08, NFR-18 | §4–7; linked entries |
| D-024 | Research workspace and reproducible comparative evaluation first-class. | FR-49, FR-50, FR-51 | §4–7; linked entries |
| D-025 | Research MVP before comprehensive prototype. | FR-55 | Release sequencing |
| D-026 | Stage 3 FR/NFR baseline provisionally adopted for Stage 5 prioritization. | Cross-cutting | Source reconciliation |
| D-027 | Refined novelty: context-sensitive, intervention-grounded, contrastive transfer rather than broad chaos/RCA combination. | Cross-cutting | Research hypothesis |
| D-028 | Eight-part logical REG experience model. | FR-02, FR-07, FR-23, FR-24, FR-28, NFR-18 | §4–7; linked entries |
| D-029 | Separate observations, interventions, hypotheses, predictions, verified findings. | FR-03, FR-06, FR-12, FR-23, FR-28, NFR-09, NFR-18 | §4–7; linked entries |
| D-030 | Version, topology, configuration, workload and evidence applicability. | FR-02, FR-03, FR-31, NFR-18 | §4–7; linked entries |
| D-031 | Competing hypotheses with distinguishable predictions tested on current evidence. | FR-25, FR-32, FR-33, NFR-09 | §4–7; linked entries |
| D-032 | Independent source, verification and lifecycle states, retaining contradictions/provenance. | FR-29, NFR-18 | §4–7; linked entries |
| D-033 | Harmful historical transfer first-class research/product concern. | FR-31 | §4–7; linked entries |
| D-034 | Human-approved follow-up experiments from unresolved diagnostic questions. | FR-13, FR-16, FR-34, FR-37, FR-54 | §4–7; linked entries |
| D-035 | Deterministic prioritization first; defer probabilistic information-gain optimization. | FR-16, FR-17, FR-54 | §4–7; linked entries |
| D-036 | Evidence-grounded RCA accuracy primary endpoint. | FR-33, FR-45 | §4–7; linked entries |
| D-037 | Matched conventional RAG, flat structured experiences and component ablations. | FR-30, FR-43 | §4–7; linked entries |
| D-038 | Within-system transfer and architecture evolution before cross-application. | FR-35 | Transfer scope |
| D-039 | RV-001 targeted review completed; novelty provisional and further validation before publication. | FR-46 | Related work/RV-001 |
| D-040 | Negative/inconclusive results valid; no forced improvement or graph storage commitment. | FR-46, FR-53 | Honest reporting |
| D-041 | Separate Research MVP and comprehensive prototype delivery/acceptance gates. | FR-55, FR-56 | Release gates |
| D-042 | 44 P0 requirements in simplest complete forms. | FR-55 | P0 allocation |
| D-043 | 9 P1 requirements after core research workflow. | FR-04, FR-08, FR-09, FR-17, FR-26, FR-27, FR-47, FR-48, FR-50 | P1 allocation |
| D-044 | Defer scheduled campaigns, cross-application experience transfer, code patch generation. | FR-18, FR-35, FR-40 | P2 deferral |
| D-045 | Network latency, service unavailability, bounded resource saturation. | FR-13, FR-14, FR-20, NFR-07 | §4–7; linked entries |
| D-046 | Manual incident initiation MVP; alerts/automated detection P1. | FR-08, FR-09, FR-10 | §4–7; linked entries |
| D-047 | Functional minimal web workspace before advanced dashboards. | FR-47, FR-49 | Minimal workspace |
| D-048 | AEGIS preferred, independent public fallback. | FR-55 | Testbed contingency |
| D-049 | Matched baselines, graph/flat, applicability and contrastive ablations. | FR-43 | §4–7; linked entries |
| D-050 | Unauthorized execution, uncontrolled failed cleanup and critical governance defects release-blocking. | FR-14, FR-19, FR-21, FR-22, FR-39, FR-55, FR-56, NFR-05, NFR-07 | §4–7; linked entries |
| D-051 | Reproducible bidirectional workflow and valid evaluation regardless of research result. | FR-34, FR-37, FR-54, FR-55 | §4–7; linked entries |
| D-052 | All 18 NFRs, incremental maturity and hardware qualification. | FR-55, FR-56 | NFR gates |
| D-053 | Prototype: >=2 independently developed applications, P0/P1, governance/recoverability/deployment. | FR-04, FR-08, FR-26, FR-47, FR-48, FR-50, NFR-17 | Release B gate |
| D-054 | Explicit justification and decision review for scope expansion. | FR-18, FR-35, FR-40 | Change control |
| D-055 | Modular Java Control Plane, separate Python Intelligence Runtime, independently isolated deterministic Fault Executor. | FR-01, FR-19, FR-38, FR-42, FR-49, NFR-01, NFR-06 | Architecture |
| D-056 | Separate on-demand Research Evaluator, protected ground truth. | FR-43, FR-44, FR-45, FR-51, NFR-06, NFR-13, NFR-17 | Evaluator isolation |
| D-057 | Domain-oriented simplified hexagonal architecture and module boundaries. | FR-42, NFR-01, NFR-02, NFR-15 | Module boundaries |
| D-058 | Java 21/Spring Boot, Python/Pydantic/FastAPI, React/TS; compatible versions pinned after qualification. | FR-42, NFR-03 | Tech qualification |
| D-059 | PostgreSQL authoritative, Flyway, restricted runtime credentials. | FR-01, FR-02, FR-41, NFR-04 | Persistence |
| D-060 | Typed relational graph and pgvector, no separate graph DB initially. | FR-28, FR-30, FR-48, NFR-18 | REG storage |
| D-061 | Evidence metadata vs immutable content-addressed artifacts, provenance/frozen snapshots. | FR-02, FR-06, FR-07, FR-23, FR-24, FR-51, NFR-08, NFR-10, NFR-13, NFR-14, NFR-18 | §4–7; linked entries |
| D-062 | Versioned REST/OpenAPI/JSON Schema, asynchronous long operations. | FR-11, FR-13, FR-41, FR-42, NFR-02 | §4–7; linked entries |
| D-063 | PostgreSQL state machines, stable operation identities, leases/fencing, bounded retries, reconciliation. | FR-10, FR-13, FR-15, FR-19, FR-21, FR-22, FR-41, NFR-04, NFR-05, NFR-08, NFR-12, NFR-14 | Durable workflows |
| D-064 | OpenTelemetry Collector, Prometheus, Loki, Tempo through scoped adapters. | FR-03, FR-05, FR-06, FR-08, FR-11, FR-27, FR-47, NFR-02, NFR-14 | §4–7; linked entries |
| D-065 | Qualify Chaos Mesh for approved families in disposable isolated test cluster. | FR-14, FR-20, FR-22, NFR-02, NFR-05, NFR-07 | Lab qualification |
| D-066 | No direct AI privilege, independently validate exact-plan grants. | FR-14, FR-15, FR-18, FR-19, FR-20, FR-21, FR-37, FR-39, NFR-06, NFR-07, NFR-08 | §4–7; linked entries |
| D-067 | Spring Security/OIDC/Keycloak and scoped application authorization. | FR-01, FR-05, FR-10, FR-15, FR-35, FR-38, FR-39, FR-49, NFR-06, NFR-08, NFR-13, NFR-17 | §4–7; linked entries |
| D-068 | Versioned local Ollama/optional external model interfaces. | FR-52, NFR-02 | §4–7; linked entries |
| D-069 | Docker Compose core and dedicated Kubernetes live test environment. | FR-20, FR-56, NFR-03 | Deployment profiles |
| D-070 | Independent monorepo, shared contracts, qualification gates before reliance on architecture. | FR-42, NFR-01, NFR-02 | Independent repo and qualification |
| D-071 | Single bounded orchestrator, specialized functional roles, no unrestricted autonomous agents. | FR-11, FR-12, FR-26, FR-52 | §4–7; linked entries |
| D-072 | Direct interfaces, Pydantic, explicit steps; defer LangGraph/multi-agent until justified. | FR-52 | §4–7; linked entries |
| D-073 | Qwen3 8B initial reasoning candidate, 4B dev fallback, larger/alternative comparison. | FR-52 | Model candidate |
| D-074 | Qwen3-Embedding-0.6B versioned, controlled reindex. | FR-30, NFR-18 | Embedding candidate |
| D-075 | Schema-constrained output, referential and independent domain/semantic validation. | FR-12, FR-25, FR-32, FR-33, FR-36, FR-52 | §4–7; linked entries |
| D-076 | Versioned prompts/structured reasoning decisions for reproducibility. | FR-52, NFR-08, NFR-10 | §4–7; linked entries |
| D-077 | Semantic retrieval, structured filtering, bounded graph traversal and provenance. | FR-30 | §4–7; linked entries |
| D-078 | Hard incompatibility gates, context coverage, transparent ranking and competing alternatives. | FR-30, FR-31, NFR-09 | §4–7; linked entries |
| D-079 | Measurable contrastive predictions, support/contradiction/unknown/inapplicable, current evidence needed. | FR-25, FR-32, FR-33, NFR-09 | §4–7; linked entries |
| D-080 | Typed scoped Control Plane tools; no unrestricted execution/network. | FR-05, FR-11, FR-19, FR-26, FR-36, FR-39, FR-40, NFR-06, NFR-17 | §4–7; linked entries |
| D-081 | Interpretable statistics/deterministic prioritization; learned rank, advanced causal/optimization deferred. | FR-09, FR-12, FR-16, FR-17, FR-27 | Deterministic-first |
| D-082 | Reviewed versioned experience accumulation; no continuous foundation-model retraining/autonomous trust. | FR-28, FR-29, FR-34, NFR-18 | §4–7; linked entries |
| D-083 | Token/tool/context/concurrency/deadline limits outside LLM. | FR-11, FR-26, FR-52, NFR-11, NFR-12, NFR-16 | §4–7; linked entries |
| D-084 | Retrieved content untrusted, independent tool authorization/evidence verification/redaction/adversarial tests. | FR-11, FR-25, FR-36, FR-38, FR-39, FR-52, NFR-06, NFR-13, NFR-17 | §4–7; linked entries |
| D-085 | Validation-selected primary model/configuration frozen before held-out. | FR-46, FR-52, NFR-10 | Freeze |
| D-086 | Matched settings/equivalent history/protected labels/controlled ablations. | FR-43, FR-46, NFR-10 | Matched evaluation |
| D-087 | S1 vs B4 EG-RCA accuracy primary confirmatory comparison. | FR-45, FR-53 | §4–7; linked entries |
| D-088 | Independent incident unit, account for scenario groups. | FR-44 | §4–7; linked entries |
| D-089 | AEGIS preferred, Online Boutique public candidate, complementary benchmarks. | Cross-cutting | Testbeds |
| D-090 | Approved three live families across workload, severity, topology, knowledge and telemetry; no-fault separate. | FR-44 | Scenario scope |
| D-091 | Independent verified intervention/effect and predefined causal/evidence criteria. | FR-23, FR-24, FR-44, FR-45 | §4–7; linked entries |
| D-092 | Agent-facing vs protected evaluator data; explicit leakage testing. | FR-44, FR-45, FR-51, NFR-06, NFR-13, NFR-17 | §4–7; linked entries |
| D-093 | Group-aware chronological partitions, no held-out tuning post-freeze. | FR-07, FR-44, FR-46, FR-53, NFR-10 | §4–7; linked entries |
| D-094 | Frozen knowledge comparison vs sequential learning separate. | FR-07, FR-44, FR-46, FR-53, NFR-10 | §4–7; linked entries |
| D-095 | B0–B7 and S1, matched conditions/information, documented differences. | FR-43, FR-53 | §4–7; linked entries |
| D-096 | Equivalent flat baseline retains applicability and contrastive verification to isolate graph retrieval. | FR-30, FR-43 | §4–7; linked entries |
| D-097 | Separate graph/applicability/contrast ablations, preserve safety/evidence validation. | FR-32, FR-43, NFR-07 | §4–7; linked entries |
| D-098 | Binary EG-RCA endpoint, predefined rubric, secondary diagnostic/retrieval/uncertainty/efficiency. | FR-33, FR-45, FR-53, NFR-09 | §4–7; linked entries |
| D-099 | Paired harmful and beneficial transfer, abstention vs wrong, stale/contradictory history. | FR-31, FR-45, FR-53 | §4–7; linked entries |
| D-100 | Incident-driven vs static/random eligible experiment prioritization, equivalent budgets. | FR-16, FR-17, FR-34, FR-54 | §4–7; linked entries |
| D-101 | Predeclared paired analysis, effect sizes/CIs/group-aware inference/multiplicity control. | FR-45, FR-46, FR-53, NFR-10 | Statistics |
| D-102 | Pilot power and hardware based sample size, no arbitrary case count. | FR-46, NFR-16 | Power/pilot |
| D-103 | Versioned manifests, frozen replay/live operational validation, reproducible scoring/analysis. | FR-07, FR-23, FR-24, FR-44, FR-46, FR-50, FR-51, FR-53, FR-56, NFR-08, NFR-10, NFR-14 | §4–7; linked entries |
| D-104 | Valid reproducible evaluation, independent governance, complete bidirectional workflows without favorable results required. | FR-16, FR-34, FR-53, FR-54, FR-55 | §4–7; linked entries |
| D-105 | Mandatory local resource-aware staged operational profiles. | FR-56, NFR-03, NFR-11, NFR-12, NFR-16 | Operating profiles |
| D-106 | HP Pavilion 16 GB H1 initial baseline; actual hardware/resource limits qualify; 16/32/64 GB profiles planning only. | NFR-03, NFR-11 | Hardware provenance |
| D-107 | Separate live acquisition and frozen replay inference by default. | FR-07 | Capture/replay |
| D-108 | Prefer dedicated Linux VM/host; no live execution before isolation and independent authorization. | FR-20, FR-22, NFR-03, NFR-05, NFR-07, NFR-17 | Lab isolation |
| D-109 | Online Boutique contingency, independent application replication prototype gate. | Cross-cutting | Second testbed gate |
| D-110 | Qwen3 4B daily dev, retain 8B primary candidate, qualify quality/throughput/memory. | FR-52, NFR-11 | Candidate model |
| D-111 | CPU-first, sequential, compact development contexts, external deadlines, qualify concurrency. | FR-52, NFR-11, NFR-12 | Resource budgets |
| D-112 | Resumable sequential batch evaluation, stable identities and frozen configuration. | FR-41, FR-46, FR-53, NFR-04, NFR-12 | Resumable run |
| D-113 | Bounded active telemetry, immutable referenced research evidence. | FR-24, FR-50, FR-51, FR-56, NFR-13 | Evidence retention |
| D-114 | Measured capacity, vertical slices and distinct delivery gates. | FR-56, NFR-11, NFR-12 | Capacity planning |
| D-115 | Target zero mandatory recurring API/cloud charges; explicit budget for paid services. | FR-52, FR-56, NFR-16 | Cost gate |
| D-116 | Independent personal infrastructure, public/authorized assets and code. | FR-56, NFR-13 | Independent infrastructure |
| D-117 | Qualify/pin compatible versions, dependencies and controlled updates. | NFR-03, NFR-15 | Version pinning |
| D-118 | Twelve qualification spikes before relying on assumptions. | FR-20, NFR-11 | Qualification ledger |
| D-119 | Preserve P0/P1, research and safety controls; defer unnecessary infra/advanced AI. | FR-55, FR-56 | Preserve scope and protections |
| D-120 | Carry constraints ledger, conditional hardware/power/cost/novelty until qualified. | FR-56, NFR-16 | Constraints ledger |
| D-121 | Consolidated blueprint; preserve D-001–D-120 and outstanding qualifications. | Cross-cutting | Reconciliation fidelity |
| D-122 | Independent monorepo with separated Control Plane, Intelligence Runtime, Fault Executor, Evaluator and workspace. | NFR-01 | Repo/runtime separation |
| D-123 | Retain original FR/NFR identities, reconcile exact catalogue, trace through implementation/acceptance. | Cross-cutting | Stable identities and traceability |
| D-124 | Seven phases, 30 primary milestones, bounded sub-milestones permitted. | Cross-cutting | Roadmap invariants |
| D-125 | Qualification-first before relying on relevant assumption. | FR-56 | Qualification gate |
| D-126 | Evidence-first investigation, controlled experiments, complete REG loop before advanced product capabilities. | Cross-cutting | Delivery sequencing |
| D-127 | Separate MVP/prototype gates. | FR-55 | Release gates |
| D-128 | Codex milestone designs, bounded prompts, verification, documentation and acceptance. | FR-56, NFR-15 | Design/review workflow |
| D-129 | Automated testing, versioned contracts, durable persistence, negative paths and controlled dependencies. | FR-41, FR-42, FR-56, NFR-04, NFR-15 | Testing and contracts |
| D-130 | Bounded branches, reviewed integration and traceable release tags; no auto acceptance. | NFR-15 | Review/integration controls |
| D-131 | Authoritative docs, append-only decisions, traceability and accurate roadmap. | FR-56, NFR-15 | Documentation authority |
| D-132 | Protected labels, frozen evaluation, reproducibility and honest reporting. | FR-53, NFR-10 | Research integrity |
| D-133 | HP Pavilion 16 GB staged operation and conditional inference/live execution. | FR-56, NFR-03 | Hardware and isolation |
| D-134 | Ideation concluded on approval; M0.1 documentation-only before feature work. | Cross-cutting | M0.1 scope |

## 9. Owner review and change ledger

| Item | Reconciliation choice | Required review |
|---|---|---|
| R-01 | 44 P0 individual descriptions and domain/milestone bindings reconstructed from approved intent, not recovered | Review all 44 bindings for suitability; approve or correct by existing ID |
| R-02 | 12 known P1/P2 capabilities preserved; wording and checks expanded | Confirm scope and no premature P2 work |
| R-03 | 18 NFR categories retained, progressive verification rather than fabricated FR-style priorities | Confirm initial evidence milestones and final release gates |
| R-04 | Qualification/FC links, planned checks, and proposed owning domains/milestones | Confirm sensible dependencies; no tests/qualification run |
| R-05 | Preserve all controlling architecture, research, security and roadmap constraints; full crosswalk | Confirm no new product commitment or change to decisions |
| R-06 | Original full wording remains unavailable; Option B is a replacement | Explicitly approve exact revision or request corrections, then authorize M0.1-B Codex task |

Review conditions: no unresolved decision conflict; all 74 entries reviewed; preserve 44/9/3; no future milestone invented for P2; all D-001–D-134 represented; 7 phases/30 primary milestones, 12 QF, 11 FC; no numerical performance/sample claims; no live authorization or feature implementation. Original source remains SOURCE_TEXT_PENDING even after a replacement becomes approved; DOC-001 may then be resolved by approved replacement and audited traceability, not by asserting recovery.

**Proposed owner review disposition (not signed):** APPROVE EXACT REPLACEMENT / CHANGES REQUESTED / REJECT. Record exact revision and approval in repository M0.1 acceptance record after authorization. No decision ID invented. After approval, run M0.1-B Codex documentation-only prompt; report actual verification and request owner acceptance. Stop before M0.2; no parent acceptance by Codex.

## 10. Validation summary

Generated inventory cross-check: 56 FR, 18 NFR, 44 P0/9 P1/3 P2; all direct decision references within D-001–D-134; all 134 decision entries retained and linked either directly or as governing scope. Full repository cross-document audit, source conflict review, actual qualification, and implementation verification have not been performed. This is a review packet, not the repository's accepted source of truth.

