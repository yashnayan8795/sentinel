# SENTINEL architecture baseline

This file remains the approved architecture baseline. Technology choices stay within that design and continue through milestone review. The current Phase 1 implementation and its scoped verification evidence are recorded in [PHASE_1_IMPLEMENTATION.md](docs/traceability/PHASE_1_IMPLEMENTATION.md); this implementation record does not silently supersede approved architecture decisions.

## Proposed components and responsibilities

- **Control Plane:** modular Java 21 / Spring Boot; authoritative workflows, authorization, durable state, and persistence. Use simplified hexagonal boundaries, domain-specific responsibilities, and explicit ports/adapters.
- **Intelligence Runtime:** separate Python FastAPI/Pydantic process for bounded reasoning orchestration, retrieval, statistical features, and interpretation. One bounded orchestrator and specialized functions; no unrestricted agent.
- **Fault Executor:** separately isolated and deterministic, without model dependency or AI privilege. It alone adapts approved fault operations after independent authorization checks.
- **Research Evaluator:** on-demand, separately restricted Python process. Ground truth, labels, and protected evaluation assets stay outside agent-accessible mounts and normal Git history.
- **Web workspace:** React/TypeScript engineering workspace, not chatbot-first.

Logical domains include applications, topology, observability, evidence, experiments, investigations, verification, knowledge, remediation, governance, research, platform, and only genuinely common shared primitives. Logical domains do not imply microservices.

## State, interfaces, and artifacts

PostgreSQL with Flyway is the proposed authoritative store for domain state and typed relational REG relationships; pgvector is proposed initially, with no separate graph database commitment. Migration and runtime credentials are separate and restricted. Metadata references immutable content-addressed artifacts through a local artifact-store interface. Frozen research evidence is protected from operational retention.

Use versioned REST/OpenAPI and JSON Schema contracts. Long operations are asynchronous and have stable identities, bounded retries, leases/fencing, short transactional transitions, and reconciliation. Do not claim exactly-once external effects. Exact schemas and migrations belong to later design milestones.

## Trust boundaries and operational flow

Keycloak OIDC and Spring Security are candidates for identity. Scope authorization by application/environment; audit, redact, and apply least privilege. AI receives typed diagnostic APIs only: no arbitrary SQL, shell, URL, unrestricted network, execution credentials, or Docker socket. The exact-plan grant binds plan revision, target, environment, limits, validity, and identity; the executor independently validates it.

Conceptual experiment flow: draft → validated → awaiting approval → exact revision approved → executing → verifying → cleanup/recovery → terminal recorded outcome. Reject or expire before execution. Abort/failure/unknown outcomes require reconciliation and cleanup; unresolved cleanup quarantines the environment. Abort/cleanup stays possible after approval expiry. Investigation flow captures current evidence, retrieves applicable history, formulates competing hypotheses, tests measurable predicates, and concludes or abstains; follow-up execution needs fresh approval.

OpenTelemetry Collector, Prometheus, Loki, and Tempo are proposed through scoped telemetry adapters. Chaos Mesh is the first fault-adapter candidate. Live action requires a dedicated isolated Kubernetes environment (prefer dedicated Linux VM/host) and qualification of each approved family. `kind` is only a candidate, not automatically a security boundary. A simulation cannot perform live actions.

Core services are proposed for Docker Compose with a separate lab environment. Capture and evaluation are separate; run only necessary services and freeze artifacts for replay. No infrastructure or configuration is created in M0.1.

## Resource-aware operation

Use distinct development (core and fixtures), replay (model plus necessary components), capture (model inactive and qualified isolated lab), and resumable sequential benchmark profiles. Full integration is allowed only within measured headroom or approved additional resources. Actual virtualization and resource capacity remain qualification work.
