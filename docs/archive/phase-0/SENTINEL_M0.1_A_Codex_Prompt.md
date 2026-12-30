# Codex instruction — SENTINEL M0.1-A: Documentation baseline

## Authorization and goal

The user has approved SENTINEL Stages 1–10, D-001 through D-134, and begun Phase 0 M0.1. Execute **M0.1-A documentation-only**, not M0.1-B, M0.2, application scaffolding or feature implementation. Parent M0.1 acceptance remains blocked by DOC-001 (exact original functional requirements catalogue reconciliation).

Read the user-provided `SENTINEL_M0.1_Approved_Baseline.md` before edits. Ask for it if absent. It is the compact approved-intent handoff, not a verbatim transcript. The original Stage 3 and Stage 5 requirement catalogue, if available, is authoritative for original text. A contradiction or missing original source must be reported, never guessed.

## Step 1 — Inspect the local workspace

- Confirm the actual current directory and Git root; ensure the target is the independent personal SENTINEL project, not AEGIS or another repo.
- List existing top-level files and applicable AGENTS.md instructions. If Git exists, run non-mutating status and diff checks and identify the baseline branch/commit. If the intended directory is not confirmed, the repo belongs to another project, or there are conflicting changes, stop and ask.
- Do not overwrite user work. Do not initialize a Git repository, create a remote, alter branches, stage, commit, merge or push unless the user separately authorizes it. If current directory is a confirmed dedicated empty/non-Git SENTINEL directory, documentation can be written there; report repository initialization separately.
- Inventory the source packet and any supplied original catalogue. Never fetch unrelated or employer code/data. Do not download external dependencies.

## Step 2 — Establish the Markdown documentation baseline

Create or update only the following documentation paths, preserving pre-existing nonconflicting user edits and using relative links to avoid duplicated or contradictory authority:

1. README.md — purpose, truthful current status (ideation approved, no feature implementation/qualification), documentation map.
2. AGENTS.md — design-before-implementation, stable IDs, bounded milestone review, no unapproved changes, forbidden AI privilege, qualification and evidence/reporting.
3. PROJECT_SPEC.md — objectives, scope, modules, P0/P1/P2, release criteria, personal hardware constraints.
4. ARCHITECTURE.md — Java Control Plane, Python Intelligence Runtime, isolated deterministic Fault Executor, isolated Research Evaluator, React workspace, persistence, typed versioned interfaces, durable orchestration, trust/deployment boundaries. Proposed compatible versions pending; no actual services or configurations.
5. DECISIONS.md — D-001 to D-134, uniquely identified and marked approved. Preserve packet intent and Stage 9 hardware refinement; disclose concise transcription rather than inventing original quotations/dates or supersessions.
6. ROADMAP.md — 7 phases, 30 primary milestones with dependencies and acceptance, M0.1 A/B, status accurate (none accepted). Retain the two delivery gates.
7. docs/PRODUCT_REQUIREMENTS.md — FR-01..FR-56 (44 P0, 9 P1, 3 P2), NFR-01..NFR-18. Distinguish confirmed identity/priority and recovered categories from original source descriptions; mark missing text SOURCE_TEXT_PENDING. The exact P1 set is FR-04,08,09,17,26,27,47,48,50 and P2 FR-18,35,40; all others P0. Do not fabricate a per-ID description or map unrecovered P0 IDs by guess. Record DOC-001 as open.
8. docs/AI_STRATEGY.md — bounded single orchestrator, CPU-first Qwen3 4B dev and 8B candidate, versioned embedding, typed schemas/tools and retrieval/verification, externally enforced budgets and validation freeze.
9. docs/RESEARCH_PROTOCOL.md — primary S1 vs B4 EG-RCA, B0–B7/S1, graph vs equivalent flat, safety-preserving ablations, independent verified labels, group/time split and frozen replay, separate reverse transfer, pilot-powered sizing, paired/group-aware analysis, negative results valid, provisional novelty.
10. docs/SECURITY.md — scoped OIDC/least privilege, independent exact-plan grants, isolated lab, abort/cleanup/quarantine, no AI privilege, evidence and evaluator protection, untrusted content and data handling.
11. docs/QUALIFICATION.md — HP Pavilion i5-1235U, 16 GB RAM, integrated Iris Xe, 327 GB free at snapshot (not benchmark), QF-01..12 not tested, FC-001..11, DOC-001. Define evidence and pass/fail/conditional status criteria; no fabricated measurements.
12. docs/traceability/REQUIREMENTS_MATRIX.md — one row per 56 FRs and 18 NFRs with ID, source status, text or pending marker, priority, controlling decision(s), module, milestone, acceptance criteria, verification evidence, implementation/acceptance state, qualifications. Missing P0 source or mapping stays pending.
13. docs/traceability/M0.1_ACCEPTANCE.md — A scope, verification results, blockers, B requirements and owner review gate. No acceptance declaration.

Do not scaffold future source directories, create build manifests, write product code, migrations, CI pipelines, Compose/Kubernetes manifests or install anything. Do not alter AEGIS. Do not run Docker/WSL/model downloads/fault injection/research evaluation. No external API, cloud cost or credentials. Do not expose ground truth. Use only files in the authorized workspace and user-provided source packet. Plan future repo layout in documentation, not by creating empty structures.

## Step 3 — Documentation verification (not application testing)

Using available local read-only commands or ephemeral checks (no committed scripts unless separately authorized):

- All 13 intended doc files exist/readable; all local relative document links resolve or clearly designate planned future paths.
- D-001..D-134 exactly once as canonical decision entries; no duplicate/gap/unapproved decision.
- 56 FR and 18 NFR unique IDs in canonical inventory and matrix; exact P1/P2 sets and P0 complement (44/9/3); missing original text remains marked.
- 7 phase groups and 30 primary milestones: 4+4+4+4+5+5+4; no milestone accepted; M0.1-A and M0.1-B as substeps only.
- All 12 QF and 11 FC entries; DOC-001 open; no invented performance values or lab/model qualifications.
- Both delivery gates, target no mandatory recurring paid services, explicit negative/inconclusive research valid, all safety controls and test conditions consistent.
- Inspect the diff/status, including untracked files, and show there are no changes outside authorized documentation. If no Git, report filename inventory and limitation rather than pretend there is a diff. Do not fake or present application tests as run.

## Step 4 — Return results and stop

Return a structured report with:
- confirmed workspace path and starting state (Git if present);
- exact file inventory and changes;
- decision, FR/NFR and milestone counts with actual verification results;
- explicitly unresolved original FR descriptions, NFR exact wording where unavailable, any source conflicts and DOC-001;
- every check actually performed, pass/fail/not run and evidence;
- scope deviations, blockers, and proposed next step M0.1-B (require original Stage 3/5 catalogue or user-reviewed replacement);
- final status: **M0.1-A ready for user review if verification passes; parent M0.1 NOT ACCEPTED; no feature implementation or next milestone begun.**

Stop and await user review. No commit, merge or push, no self-approval.
