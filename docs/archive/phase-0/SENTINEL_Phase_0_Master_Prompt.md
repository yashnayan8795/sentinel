# SENTINEL — Phase 0: Complete Engineering Foundation

## 1. Assignment

Act as the senior software architect, backend engineer, AI engineer and technical qualification engineer responsible for completing SENTINEL Phase 0.

SENTINEL is an independent, system-agnostic, AI-driven reliability engineering platform combining controlled chaos experimentation, evidence-grounded incident investigation and bidirectional reliability knowledge transfer through a Reliability Experience Graph (REG).

Repository:
https://github.com/yashnayan8795/sentinel.git

All ten ideation stages and decisions D-001 through D-134 have been approved.

M0.1-A has already received owner acceptance. Verify and preserve its baseline rather than unnecessarily recreating it.

The objective of this assignment is to coordinate completion of:

- M0.1-B — Requirements Reconciliation and Documentation Audit.
- M0.2 — Hardware and Compatibility Inventory.
- M0.3 — Core Technology Qualification.
- M0.4 — Architecture and Integration Feasibility.
- Final Phase 0 Acceptance Audit.

Execute these milestones sequentially, subject to the checkpoints defined below.

Do not begin Phase 1 or implement production product features.

## 2. Mandatory source inspection

Before making any changes, locate and read:

- AGENTS.md
- README.md
- PROJECT_SPEC.md
- ARCHITECTURE.md
- DECISIONS.md
- ROADMAP.md
- docs/PRODUCT_REQUIREMENTS.md
- docs/AI_STRATEGY.md
- docs/RESEARCH_PROTOCOL.md
- docs/SECURITY.md
- docs/QUALIFICATION.md
- docs/traceability/REQUIREMENTS_MATRIX.md
- docs/traceability/M0.1_ACCEPTANCE.md

Additionally, read these supplied reference documents:

- SENTINEL_M0.1_Approved_Baseline.md
- SENTINEL_M0.1_A_Codex_Prompt.md
- SENTINEL_M0.1_B_Reconciled_Requirements_Catalogue.md
- SENTINEL_M0.1_B_Codex_Prompt.md

Read applicable nested AGENTS.md files before modifying any corresponding directory.

The 134 approved decisions are authoritative. The proposed Option B replacement catalogue must not silently supersede original requirement meanings.

If any mandatory source is unavailable, identify the missing source and stop the affected work package.

## 3. Workspace and Git baseline

Before implementation:

1. Determine the current working directory and Git repository root.
2. Verify that this is the independent personal SENTINEL repository.
3. Verify the configured remote.
4. Record the current branch and commit.
5. Inspect staged, unstaged and untracked changes.
6. Review existing implementation and qualification artifacts.
7. Determine the actual milestone status.
8. Identify discrepancies between repository documentation and the approved project baseline.

Run appropriate non-mutating commands, including:

- git rev-parse --show-toplevel
- git remote -v
- git status --short
- git branch --show-current
- git log -5 --oneline
- git diff
- git diff --cached

Do not overwrite unrelated user changes.

Do not reset, rebase, force-push, delete branches, commit, merge, tag or push without separate authorization.

Do not modify AEGIS or any Airbus repository.

Preserve the starting commit and file inventory in the milestone verification evidence.

## 4. Mandatory architectural constraints

Preserve the approved architecture:

### Application components

- Modular Java 21 and Spring Boot Control Plane.
- Python Intelligence Runtime using FastAPI and Pydantic.
- Independently isolated deterministic Fault Executor.
- Separate on-demand Research Evaluator.
- React and TypeScript web workspace.

### Infrastructure

- PostgreSQL as the authoritative transactional store.
- Flyway for controlled database migrations.
- pgvector for semantic retrieval.
- Relational typed graph representation for REG.
- Immutable, content-addressed evidence artifacts.
- OpenTelemetry Collector.
- Prometheus.
- Grafana Loki.
- Grafana Tempo.
- Keycloak and OpenID Connect.
- Docker Compose for staged local deployment.
- Dedicated isolated Kubernetes test environment.
- Chaos Mesh as the initial fault infrastructure candidate.

### AI strategy

- Bounded agentic reasoning.
- Explicit Python reasoning functions and provider interfaces.
- Qwen3 4B for development.
- Qwen3 8B as the preferred research qualification candidate.
- Qwen3-Embedding-0.6B as the initial embedding candidate.
- Ollama as the local-first inference candidate.
- Typed structured outputs.
- Independent evidence verification.
- Human-approved execution.
- External inference and diagnostic budgets.

Do not introduce Neo4j, Kafka, Redis, RabbitMQ, Temporal, LangGraph, unrestricted multi-agent systems or additional mandatory infrastructure without an approved architectural change.

Technology selection does not constitute version compatibility qualification.

## 5. Hardware-specific constraints

The initial development machine is:

- HP Pavilion 14-dv2xxx.
- Intel Core i5-1235U.
- 10 physical CPU cores and 12 logical processors.
- 16 GB installed RAM, approximately 15.7 GB usable.
- Intel Iris Xe integrated graphics.
- Windows 11 Home Single Language.
- Approximately 327 GB free storage at the previously reported snapshot.

These specifications are a recorded baseline, not current measured capacity.

Recheck actual hardware and available resources.

Apply the following limitations:

- CPU-first inference.
- Single concurrent model invocation initially.
- Compact development contexts of approximately 2,048–4,096 tokens.
- Qwen3 4B as the daily development model.
- Load Qwen3 8B separately when qualifying it.
- Do not assume dedicated GPU acceleration.
- Stop unnecessary services while running inference.
- Separate live evidence capture from research replay evaluation.
- Do not run all SENTINEL and AEGIS infrastructure concurrently by default.
- Retain sufficient host memory and storage headroom.
- Do not modify permanent system configuration, BIOS, WSL configuration or Docker resource allocation without explicit approval.

No mandatory paid infrastructure, cloud account or external LLM API may be introduced.

## 6. Execution and approval policy

Use the following lifecycle for each milestone:

PLANNED → DESIGN_REVIEWED → IMPLEMENTATION_APPROVED → IN_PROGRESS → VERIFIED → ACCEPTANCE_REVIEW → ACCEPTED

Also support:

- BLOCKED
- CHANGES_REQUESTED
- DEFERRED

Perform safe read-only inspection and prepare the milestone design first.

Before modifying the repository for a milestone, present its proposed scope, affected files, commands, expected resources and acceptance criteria.

Obtain owner approval at the implementation checkpoint.

Where an actual dependency installation, container download, model download, privileged operation, system configuration change or live intervention is needed, obtain the appropriate explicit authorization.

After implementation and verification, stop for milestone acceptance.

Once the owner accepts the milestone, proceed to the next milestone without requiring a new master prompt.

The owner must accept each milestone. Do not self-approve.

Never report planned work, simulated behavior or unexecuted commands as successful qualification.

---

# M0.1-B — Requirements Reconciliation and Documentation Audit

## 7. Objective

Establish a complete, consistent and traceable product requirements baseline without introducing application code.

## 8. Original functional requirements reference

Use the following original Stage 3 requirement mappings when reconciling the proposed Option B catalogue.

### System discovery

- FR-01: Register applications and environments.
- FR-02: Discover and represent service dependencies.
- FR-03: Maintain versioned architecture snapshots.
- FR-04: Support manual topology corrections.

### Observability

- FR-05: Query logs, metrics and distributed traces.
- FR-06: Correlate evidence across services and time windows.
- FR-07: Establish representative steady-state behavior.
- FR-08: Integrate external alert sources.
- FR-09: Detect operational anomalies.

### Experimentation

- FR-10: Generate architecture-aware failure hypotheses.
- FR-11: Generate structured experiment specifications.
- FR-12: Validate experiment safety and feasibility.
- FR-13: Require human approval before execution.
- FR-14: Execute approved experiments through adapters.
- FR-15: Monitor, abort and clean up experiments.
- FR-16: Evaluate expected versus observed behavior.
- FR-17: Prioritize experiments using historical findings.
- FR-18: Schedule experiment campaigns.

### Incident investigation

- FR-19: Accept manually or externally initiated incidents.
- FR-20: Collect relevant current telemetry.
- FR-21: Retrieve applicable historical experiences.
- FR-22: Generate and rank root cause hypotheses.
- FR-23: Evaluate supporting and contradictory evidence.
- FR-24: Produce evidence-linked investigation reports.
- FR-25: Abstain when evidence is insufficient.
- FR-26: Support interactive engineer investigation.
- FR-27: Correlate related incident records.

### Knowledge management

- FR-28: Persist structured reliability experiences.
- FR-29: Record evidence provenance and context.
- FR-30: Support experiment-to-incident knowledge transfer.
- FR-31: Support incident-to-experiment knowledge transfer.
- FR-32: Validate experience applicability.
- FR-33: Track contradictory and superseded knowledge.
- FR-34: Provide engineer review of experiences.
- FR-35: Support cross-application experience transfer.

### Remediation

- FR-36: Generate corrective recommendations.
- FR-37: Generate remediation validation experiments.
- FR-38: Compare pre-change and post-change behavior.
- FR-39: Track remediation outcomes.
- FR-40: Generate proposed source-code patches.

### Governance

- FR-41: Authenticate users and enforce permissions.
- FR-42: Enforce environment and action restrictions.
- FR-43: Maintain approval and execution audit records.
- FR-44: Provide emergency stop capability.
- FR-45: Manage model and tool access policies.
- FR-46: Enforce investigation resource budgets.

### Engineering workspace

- FR-47: Provide system and incident dashboards.
- FR-48: Visualize topology and reliability experiences.
- FR-49: Provide experiment and approval workspaces.
- FR-50: Export investigation and experiment reports.

### Research

- FR-51: Execute comparable RCA baselines.
- FR-52: Maintain isolated ground-truth labels.
- FR-53: Record model, dataset and configuration versions.
- FR-54: Measure accuracy, efficiency and unsupported claims.
- FR-55: Evaluate negative knowledge transfer.
- FR-56: Export reproducible benchmark results.

## 9. Requirement priorities

Preserve:

- 44 P0 functional requirements.
- 9 P1 functional requirements.
- 3 P2 functional requirements.
- 18 mandatory progressive non-functional requirements.

P1 identities:

FR-04, FR-08, FR-09, FR-17, FR-26, FR-27, FR-47, FR-48 and FR-50.

P2 identities:

FR-18, FR-35 and FR-40.

All other functional requirements are P0.

The Research MVP includes all P0 requirements in their simplest complete forms. The full prototype includes all P0 and P1 requirements.

Apply approved incremental scope decisions. For example, FR-19's initial MVP implementation supports manual incident initiation; external alert integration is delivered later under FR-08.

## 10. Non-functional requirements

Preserve all 18 identities and meanings:

- NFR-01 — Modularity.
- NFR-02 — Extensibility.
- NFR-03 — Portability.
- NFR-04 — Reliability.
- NFR-05 — Recoverability.
- NFR-06 — Security.
- NFR-07 — Safety.
- NFR-08 — Auditability.
- NFR-09 — Explainability.
- NFR-10 — Reproducibility.
- NFR-11 — Performance.
- NFR-12 — Scalability.
- NFR-13 — Privacy.
- NFR-14 — Observability.
- NFR-15 — Maintainability.
- NFR-16 — Cost control.
- NFR-17 — Data isolation.
- NFR-18 — Knowledge integrity.

Do not invent quantitative performance guarantees before hardware qualification.

## 11. Catalogue reconciliation

Compare the original requirement mappings supplied above against:

- The existing repository requirements.
- The proposed Option B catalogue.
- The approved decision register.
- Subsequent approved scope and architectural refinements.

Produce a discrepancy ledger containing:

- Requirement ID.
- Original capability.
- Proposed replacement capability.
- Conflicting or missing semantics.
- Recommended reconciliation.
- Applicable decisions.
- Proposed acceptance criteria and milestone mapping.

Retain useful additional detail from the proposed catalogue under the correct original requirement IDs or as supporting technical constraints.

Do not silently introduce altered definitions.

Present the reconciled catalogue and discrepancy ledger for owner approval before making it authoritative.

The previously supplied M0.1-B prompt and its catalogue hash refer to an earlier draft. Do not reuse that hash for a modified catalogue. Record the actual approved revision and actual calculated hash.

## 12. Documentation changes

After approval, update the relevant authoritative files:

- docs/PRODUCT_REQUIREMENTS.md
- docs/traceability/REQUIREMENTS_MATRIX.md
- docs/traceability/M0.1_ACCEPTANCE.md
- docs/QUALIFICATION.md
- DECISIONS.md
- ROADMAP.md
- README.md
- PROJECT_SPEC.md
- Other existing authoritative documents only where consistency corrections are required.

Each requirement must have:

- Stable identity.
- Priority.
- Approved description.
- Source provenance.
- Responsible domain.
- Applicable decision references.
- Planned implementation milestone or deferred status.
- Applicable qualification constraints.
- Testable acceptance criteria.
- Planned verification evidence.
- Separate implementation, verification and acceptance statuses.

Preserve all 134 approved decisions, seven phases, 30 primary milestones, 12 qualification experiments and 11 feasibility constraints.

## 13. M0.1-B verification

Verify:

- Exactly 56 unique FR identities.
- Exactly 18 unique NFR identities.
- Correct 44/9/3 priority allocation.
- Original requirement ID-to-capability alignment.
- Exact approved P1 milestone assignments.
- No scheduled implementation for deferred P2 requirements.
- Exactly 134 canonical approved decisions.
- All relative documentation links.
- Requirement-to-milestone traceability.
- Architecture and research consistency.
- Documentation-only changes.

Resolve DOC-001 only after the reconciled catalogue is approved and its incorporation verified.

Record M0.1-B as awaiting acceptance.

Stop for owner approval before accepting parent M0.1 or proceeding to M0.2.

---

# M0.2 — Hardware and Compatibility Inventory

## 14. Objective

Establish the real development environment and determine which SENTINEL workloads can safely operate on the available hardware.

M0.2 must be assessment-first. Do not install missing dependencies merely to make the inventory appear complete.

## 15. Hardware inventory

Determine and record:

- CPU model, physical cores and logical processors.
- Installed and currently available memory.
- GPU model and applicable acceleration support.
- Available disk capacity and storage type.
- Operating system and architecture.
- Virtualization availability.
- WSL availability and installed distributions.
- Docker Desktop and Linux engine readiness.
- Existing resource allocation.
- Relevant development environment limitations.

On Windows, use suitable read-only PowerShell commands, including:

- Get-CimInstance Win32_ComputerSystem
- Get-CimInstance Win32_Processor
- Get-CimInstance Win32_PhysicalMemory
- Get-CimInstance Win32_VideoController
- Get-PSDrive -PSProvider FileSystem
- wsl --status
- wsl --list --verbose

Use the actual environment's equivalent commands if the workspace uses Linux or WSL.

Do not assume the environment in which Codex executes is identical to the host laptop.

## 16. Development tool inventory

Identify installed versions and availability of:

- Git.
- Java and JAVA_HOME.
- Maven.
- Python and package/environment tooling.
- Node.js and npm.
- Docker.
- Docker Compose.
- Ollama.
- Kubernetes CLI.
- Helm.
- Local Kubernetes tooling.
- Relevant testing tools.

Run version commands only where available.

Classify each dependency:

- AVAILABLE_COMPATIBLE
- AVAILABLE_UNQUALIFIED
- VERSION_MISMATCH
- NOT_INSTALLED
- NOT_ACCESSIBLE
- NOT_REQUIRED_YET

Do not expose credentials, tokens, environment secrets or personally identifying machine serial numbers in committed documentation.

## 17. Compatibility planning

Prepare a candidate compatibility matrix covering:

- Java 21 and Spring Boot.
- Maven.
- Python, FastAPI and Pydantic.
- Node.js, React, TypeScript and Vite.
- PostgreSQL, pgvector and Flyway.
- Docker Compose.
- Ollama, Qwen3 and the embedding candidate.
- Keycloak.
- OpenTelemetry and telemetry backends.
- Kubernetes, Helm and Chaos Mesh.

Use official documentation to validate version compatibility where network access is authorized.

Distinguish documented compatibility from locally demonstrated compatibility.

Do not select the newest version automatically.

## 18. Resource planning

Define proposed profiles for:

1. Core development.
2. Diagnostic research replay.
3. Live experiment acquisition.
4. Sequential benchmark execution.
5. Full integration qualification.

For each profile record:

- Required components.
- Components that must remain stopped.
- Proposed memory budget.
- CPU and concurrency limits.
- Storage requirements.
- Model loading policy.
- Required qualification prerequisites.

Do not classify an isolated live environment as safe merely because Docker or Kubernetes starts successfully.

## 19. M0.2 deliverables

Update the qualification documentation and roadmap with:

- Actual hardware inventory.
- Runtime and development tool inventory.
- Candidate version matrix.
- Missing dependencies.
- Resource profile recommendations.
- Recommended installation order.
- Initial risk and blocker register.
- QF-01 evidence.
- Initial QF-12 resource inventory evidence.

Create a reproducible read-only inventory script under scripts/qualification if approved.

Any script must be safe to execute repeatedly and must not install software or modify machine configuration.

## 20. M0.2 acceptance criteria

- Actual hardware and execution environment are identified.
- Missing tools and version conflicts are documented.
- Resource profiles are defined.
- Dependencies are classified accurately.
- No unapproved system modifications occurred.
- Qualification results are distinguished from assumptions.
- No false claim that live execution is safe.

Provide verification evidence and stop for M0.2 acceptance.

---

# M0.3 — Core Technology Qualification

## 21. Objective

Build small, isolated technical proofs establishing that the selected core technologies can operate together on the qualified development environment.

These are qualification artifacts, not Phase 1 application skeletons.

Use a clearly separated directory such as qualification/core or another owner-approved path.

Do not place experimental code inside future production modules unless specifically authorized.

## 22. Dependency setup

Before installation:

1. Present the missing dependency list.
2. Recommend exact candidate versions.
3. Explain compatibility and installation requirements.
4. Estimate download size and resource consumption where available.
5. Obtain approval.

Prefer:

- Project-local dependency isolation.
- Maven Wrapper.
- Python virtual environments and locked dependencies.
- Local Node dependencies and lockfiles.
- Pinned container images.
- Explicit, isolated configuration.

Do not perform global upgrades or remove unrelated installed software.

## 23. Java and Spring Boot qualification

Create a minimal disposable qualification application using Java 21 and a compatible Spring Boot version.

Demonstrate:

- Successful compilation.
- Application startup.
- Health endpoint.
- Basic versioned REST endpoint.
- JSON serialization and validation.
- At least one positive test.
- At least one invalid-request test.
- Successful shutdown.

Use Maven Wrapper and record the exact build and verification commands.

Do not implement production SENTINEL domains.

## 24. Python Intelligence Runtime qualification

Create a minimal FastAPI qualification application.

Demonstrate:

- Isolated dependency environment.
- Application startup.
- Health endpoint.
- Pydantic request and response validation.
- Structured diagnostic placeholder response.
- Invalid-input rejection.
- Automated pytest verification.

Use deterministic fixtures and clearly label any stubbed functionality.

Do not implement production agents or REG reasoning.

## 25. React and TypeScript qualification

Create a minimal React and TypeScript qualification workspace.

Demonstrate:

- Reproducible dependency installation.
- Development server startup.
- Successful TypeScript checking.
- Production build.
- A simple integration with an authorized qualification API.
- Loading, success and error states.

Do not build the complete SENTINEL dashboard.

## 26. PostgreSQL and Flyway qualification

Demonstrate:

- Successful connection to an isolated PostgreSQL instance.
- Compatible database driver.
- Restricted application credentials.
- Separate migration credentials.
- A small qualification-only Flyway migration.
- Basic transactional persistence.
- Read and write verification.
- Invalid-data rejection.
- Persistence across an authorized restart.

Use synthetic qualification data.

Do not create the production SENTINEL database schema.

## 27. Cross-runtime compatibility

Demonstrate a minimal workflow:

React test interface → Java qualification API → Python qualification API → structured response.

Where appropriate, persist a synthetic qualification record in PostgreSQL.

Verify:

- Compatible JSON contracts.
- Successful request handling.
- Invalid response rejection.
- Python runtime unavailability handling.
- Database connection failure handling.
- Bounded request timeout.
- No sensitive internal error disclosure.

Add appropriate automated contract and integration tests.

## 28. Ollama and local-model qualification

After obtaining approval for the model downloads, qualify:

- Local Ollama connectivity.
- Qwen3 4B as the first development model.
- Qwen3 8B as the preferred research candidate, if hardware conditions permit.
- Qwen3-Embedding-0.6B where resource conditions permit.

Use representative synthetic reliability engineering tasks:

- Generate a structured hypothesis.
- Select a permitted diagnostic tool.
- Interpret a small telemetry summary.
- Identify contradictory evidence.
- Produce an inconclusive diagnosis when evidence is insufficient.

Measure:

- Model identity and digest where available.
- Quantization.
- Context settings.
- Input and output token usage.
- Inference latency.
- Generation throughput.
- Host memory consumption.
- CPU/GPU usage where measurable.
- Schema compliance.
- Deadline violations.

Begin with one request at a time.

Stop other heavy workloads when necessary.

Do not claim that the preferred research model is finally selected. Final selection occurs on development and validation cases before M5.3 protocol freeze.

If Qwen3 8B fails qualification, retain it as an unqualified candidate and record the observed limitation. Do not silently change the approved model strategy.

## 29. M0.3 acceptance criteria

- Qualified Java and Python builds.
- Qualified frontend build.
- PostgreSQL connection and migration proof.
- Minimal cross-runtime communication.
- Positive and negative integration checks.
- Local model-provider proof or an accurately documented conditional blocker.
- Actual measured resource consumption.
- Reproducible commands and configuration.
- Clean shutdown of qualification resources.
- No production feature implementation.

Record QF-02, the applicable preliminary QF-03 results and the relevant NFR evidence.

Provide a complete report and stop for M0.3 acceptance.

---

# M0.4 — Architecture and Integration Feasibility

## 30. Objective

Evaluate SENTINEL's highest-risk architectural assumptions using isolated, synthetic and reproducible experiments.

Use approved qualification-only artifacts, preferably within a dedicated qualification directory.

Do not implement Phase 1 production services.

## 31. REG persistence qualification

Using PostgreSQL and pgvector, demonstrate a minimal representation of:

- Application context.
- Architecture snapshot.
- Reliability experience.
- Typed relationship.
- Evidence reference.
- Hypothesis and diagnostic prediction.
- Verification status.
- Applicability constraint.
- Version and provenance.

Use the approved eight-part experience model:

e = (C, I, B, O, H, V, P, A)

Validate:

- Relationship integrity.
- Scoped retrieval.
- Versioned experience records.
- Contradictory findings.
- Historical provenance.
- Exact vector similarity retrieval.
- Bounded relationship traversal.
- Equivalent flat structured representation.

Generate real embeddings using the qualified provider when practical. Synthetic vectors are permitted for database mechanics tests, but must not be presented as embedding-model qualification.

Record findings under QF-04.

Do not implement the complete production Reliability Experience Graph.

## 32. Identity and authorization qualification

Using the qualified Keycloak and OIDC integration, demonstrate:

- Test-user authentication.
- Valid token verification.
- Invalid token rejection.
- Expired token rejection.
- Application-scoped access.
- Cross-application access denial.
- Role-based authorization.

Use test identities and non-production credentials.

Do not commit secrets or real user tokens.

Record findings under QF-05.

## 33. Observability qualification

Using a synthetic instrumented workload or an independently approved test application, demonstrate:

- Metrics collection through OpenTelemetry and Prometheus.
- Log collection and query through Loki.
- Trace collection and query through Tempo.
- Stable service identification.
- Bounded telemetry queries.
- Time-window correlation.
- Missing and partial telemetry handling.

Start each required infrastructure component selectively to respect the 16 GB hardware limitation.

Record supporting evidence under QF-06.

Do not assume AEGIS is ready without verifying the relevant integration requirements.

## 34. Evidence and artifact qualification

Demonstrate a minimal evidence reference containing:

- Evidence identity.
- Application and environment identity.
- Architecture version.
- Observation interval.
- Source type.
- Content hash.
- Artifact reference.
- Provenance.
- Completeness status.

Verify:

- Content-addressed artifact storage.
- Checksum validation.
- Detection of modified or missing content.
- Scope enforcement.
- Frozen evidence retrieval.
- Operational retention separation from immutable research evidence.

Use synthetic or explicitly authorized data only.

## 35. Replay qualification

Create a small frozen diagnostic case using synthetic evidence.

Demonstrate reproducible:

- Metrics queries.
- Log retrieval.
- Trace retrieval.
- Baseline comparison.
- Evidence reference resolution.
- Equivalent evidence availability across two diagnostic executions.

Record an initial QF-10 feasibility result.

Do not claim that final research replay has been qualified until the later integrated evaluation verifies the complete behavior.

## 36. Durable workflow feasibility

Create a small, isolated workflow proof that demonstrates:

- Stable operation identity.
- Persisted lifecycle state.
- Idempotent submission.
- Transactional state transition.
- Worker lease.
- Fencing against stale results.
- Bounded retry.
- Simulated interruption and recovery.
- Explicit unknown external outcome.

Use a deterministic mock executor that is physically incapable of injecting real faults.

Verify duplicate submissions and process interruptions.

Do not claim exactly-once external execution.

Record preliminary evidence relevant to QF-09. Final executor recovery qualification remains associated with the applicable later milestones.

## 37. Fault Executor and lab feasibility

Assess, but do not automatically activate:

- Dedicated test VM or host.
- Kubernetes compatibility.
- Container runtime compatibility.
- Chaos Mesh compatibility.
- Restricted execution identity.
- Target and namespace allowlists.
- Resource and duration boundaries.
- Emergency abort.
- Cleanup verification.
- Quarantine after unresolved cleanup.

The AI runtime must never receive Kubernetes privileges, unrestricted host access or container-runtime sockets.

Ordinary container separation alone must not be treated as sufficient proof of privileged operational isolation.

During Phase 0, a simulated executor and feasibility design are acceptable.

Do not apply network latency, service unavailability or resource saturation to a live system without separate explicit approval and independently demonstrated isolation.

QF-07 and QF-08 remain mandatory before live execution, with final qualification at the approved M3.3 gate.

If adequate isolation cannot be demonstrated, record the blocker and keep live execution disabled.

## 38. Research separation feasibility

Create a synthetic qualification scenario demonstrating:

- Separate investigator-facing evidence and evaluator-only ground truth.
- Restricted credentials.
- Agent-facing tools cannot access protected labels.
- No fault-answer leakage through identifiers or ordinary artifacts.
- Frozen evaluation configuration.
- Reproducible independent scoring.

Use simple fixture-based diagnostic methods to verify the evaluation interface.

Do not claim that production baselines B0–B7 and S1 have been implemented.

Record preliminary evidence relevant to QF-11. Complete research qualification remains part of the approved later milestones.

## 39. Resource and operating-cost pilot

Measure the actual resource utilization of the qualified components and profiles.

Record:

- Peak and representative memory utilization.
- CPU usage.
- Model inference latency.
- Model throughput.
- Container image storage.
- Database storage.
- Telemetry artifact size.
- Startup and shutdown behavior.
- Resource contention.
- Failures caused by insufficient resources.

Where possible, compare measurements across:

- Core platform only.
- Model inference only.
- Core platform with a local model.
- Instrumented test workload.
- Frozen replay evaluation.

Do not run a full-stack stress test that risks exhausting the available machine.

Do not activate paid services.

Record applicable QF-12 measurements and their limitations.

## 40. M0.4 acceptance criteria

Produce and verify appropriate qualification-only evidence for:

- REG and vector persistence.
- OIDC and scoped authorization.
- Observability adapters.
- Evidence artifact integrity.
- Replay feasibility.
- Durable workflow feasibility.
- Fault-execution isolation assessment.
- Research ground-truth separation.
- Measured operating-resource limits.

Classify every result as:

- PASS
- CONDITIONAL_PASS
- FAIL
- NOT_TESTED

Every conditional pass must state its operating limits.

Every failed or untested item must state its blocker, impact, next action and milestone at which resolution is required.

Do not mark a qualification as passed based only on architecture documentation, successful installation or mock behavior.

Stop for M0.4 acceptance.

---

# Final Phase 0 Consolidation

## 41. Qualification gate integrity

Maintain all twelve approved qualification gates:

- QF-01 — Hardware and runtime inventory.
- QF-02 — Core platform startup.
- QF-03 — Local model inference.
- QF-04 — REG persistence.
- QF-05 — Identity and security.
- QF-06 — Observability.
- QF-07 — Lab isolation.
- QF-08 — Fault catalog.
- QF-09 — Durable workflow recovery.
- QF-10 — Evidence replay.
- QF-11 — Research separation.
- QF-12 — Capacity and cost pilot.

Distinguish initial feasibility evidence from final integrated qualification.

Do not prematurely move later acceptance gates into Phase 0.

Phase 0 can be accepted with explicitly assigned future qualification dependencies when they do not block Phase 1 foundations.

A safety-sensitive capability remains disabled until its own mandatory gate is passed.

## 42. Research constraints

Preserve the approved research design:

- Primary comparison: S1 versus B4.
- Primary endpoint: evidence-grounded RCA accuracy.
- Baselines B0–B7 and S1.
- Equivalent flat structured B5 baseline.
- Applicability ablation B6.
- Contrastive verification ablation B7.
- No removal of independent safety controls in ablations.
- Historical knowledge is diagnostic guidance, not current causal proof.
- Independent experimental incidents.
- Group-aware chronological partitions.
- Protected evaluator-only ground truth.
- Frozen replay comparisons.
- Separate sequential learning evaluation.
- Negative and beneficial knowledge-transfer measurement.
- Pilot-driven statistical power and sample sizing.
- Honest reporting of negative and inconclusive findings.
- Continued novelty validation before publication.

Do not conduct held-out research evaluation during Phase 0.

## 43. Final repository audit

Upon completing the Phase 0 work packages:

1. Verify all authoritative documentation.
2. Verify decisions D-001–D-134.
3. Verify all 56 FR and 18 NFR identities.
4. Verify requirement semantics and priority allocation.
5. Verify the 30-milestone roadmap.
6. Verify the 12 QF and 11 FC records.
7. Inspect all actual changed files.
8. Execute applicable qualification tests.
9. Verify reproducible installation and execution instructions.
10. Verify that temporary resources were safely stopped.
11. Confirm that no production features were implemented.
12. Confirm that no secrets, protected labels, model weights or large telemetry artifacts are staged or committed.
13. Check the final Git diff and repository status.
14. Document all unresolved constraints and future blocking gates.

Do not run broad cleanup commands, delete unrelated database volumes or remove existing Docker images and containers belonging to other projects.

## 44. Required deliverables

Provide:

- Reconciled requirements catalogue.
- Updated requirements traceability matrix.
- Updated decision and roadmap references.
- Hardware and runtime inventory.
- Compatibility matrix.
- Approved qualification scripts and isolated technical proofs.
- Synthetic qualification fixtures.
- Automated qualification tests.
- Measured resource results.
- Qualification and feasibility constraint ledger.
- Reproducible execution instructions.
- Final Phase 0 acceptance report.

Maintain authoritative documentation in the existing repository structure.

Do not duplicate entire specifications into multiple competing documents.

## 45. Final reporting format

Return a structured report containing:

### A. Executive status

- Current milestone.
- Accepted predecessor.
- Overall Phase 0 progress.
- Readiness for owner review.

### B. Repository baseline

- Repository root.
- Branch.
- Starting commit.
- Initial and final Git status.

### C. Milestone execution

For each milestone, provide:

- Objective.
- Approved scope.
- Actual implemented work.
- Changed files.
- Verification commands.
- Actual results.
- Acceptance criteria coverage.
- Blockers.
- Qualification status.

### D. Technology compatibility matrix

For each relevant technology, provide:

- Selected candidate version.
- Installed version.
- Tested version.
- Qualification status.
- Compatibility evidence.
- Known limitations.

### E. Qualification summary

Report QF-01 through QF-12 individually, distinguishing:

- Initial feasibility.
- Partial qualification.
- Final qualification.
- Not tested.
- Required future verification.

### F. Test summary

Report actual executed tests:

- Total.
- Passed.
- Failed.
- Skipped.
- Not run.
- Reason for any skip or omission.

### G. Requirements and decision audit

Confirm the preserved requirement identities, priority distribution, decision count, roadmap and architectural constraints.

### H. Resource measurements

Report measured memory, CPU, storage and inference behavior, including the operating profile used.

### I. Outstanding issues

List:

- Blocking issues.
- Non-blocking limitations.
- Deferred qualifications.
- Required owner decisions.
- Recommended next actions.

### J. Final disposition

Return one of:

- PHASE_0_VERIFIED_AWAITING_OWNER_ACCEPTANCE
- PHASE_0_CONDITIONALLY_VERIFIED_AWAITING_OWNER_REVIEW
- PHASE_0_BLOCKED
- CHANGES_REQUESTED

Do not declare Phase 0 accepted without owner approval.

## 46. Final stopping condition

Once the final Phase 0 verification report is prepared, stop.

Do not proceed to M1.1 or any other Phase 1 activity.

Do not commit or push changes automatically.

Request explicit owner acceptance of Phase 0 and report whether the project is ready to begin Phase 1 — Control Plane Foundations.

Begin now with read-only repository inspection and M0.1-B reconciliation design.