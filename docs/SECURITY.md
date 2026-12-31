# Security and safety baseline

## Identity, authorization, and execution

The Phase 1 Control Plane uses Keycloak OIDC and Spring Security with configurable issuer and audience, JWT validation, role mapping, stateless requests, and exact application/environment scope pairs. Durable audit storage derives actors from authenticated token subjects and denies runtime mutation. The workspace uses authorization code with PKCE and session-scoped storage. Current implementation and verification limits are recorded in [PHASE_1_IMPLEMENTATION.md](traceability/PHASE_1_IMPLEMENTATION.md). Exact-plan approval binds revision, target, environment, limits, validity, and approving identity. The executor independently validates the grant; any configuration change requires new approval.

AI may use typed diagnostic interfaces only. It receives no arbitrary SQL, shell, URL, unrestricted network capability, execution credentials, or Docker socket. The deterministic Fault Executor is separately isolated and has no model dependency or AI privilege. A simulation must never perform live actions.

## Lab and recovery

Keep live fault operations disabled until a dedicated isolated Kubernetes lab (preferably a dedicated Linux VM/host) and each approved family pass QF-07/QF-08. `kind` is a candidate, not an automatic security boundary. Initial families are bounded network latency, service unavailability, and resource saturation; no unapproved family.

Abort and cleanup stay available after approval expiry. Reconcile duplicate, restarted, failed, or unknown operations. Quarantine an environment if cleanup remains unresolved. Do not claim exactly-once external effects.

## AI, evidence, and research data

Treat retrieved content as untrusted. Apply redaction, adversarial tests, schema/domain validation, and independent authorization/semantic checks. Historical experience is a hypothesis source, not proof. Promote experience only by review; never auto-escalate trust.

Protect evaluator labels, ground truth, model weights, credentials, and raw telemetry outside agent-accessible mounts and normal Git history. Separate capture from evaluation, freeze immutable evidence for replay, and keep operational retention from deleting frozen research evidence. No employer data or accounts.

## Threats and qualification

Threats include unauthorized execution, plan substitution, cross-application/environment data access, prompt/tool manipulation, sensitive telemetry exposure, evaluator leakage, duplicate/restarted operations, and incomplete cleanup. Applicable qualification evidence is tracked in [QUALIFICATION.md](QUALIFICATION.md). Synthetic scope, token-claim, append-only audit and policy-budget tests passed. The owner reviewed the real Keycloak/browser role and scope denials; QF-05 is PASS for that bounded identity/access scope. QF-07/QF-08 and other future safety qualifications remain NOT_TESTED. No live execution is enabled; live fault actions remain disabled.
