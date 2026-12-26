# AI strategy

## Design

Use one bounded orchestrator with specialized functions, explicit steps, direct versioned provider interfaces, Pydantic schemas, and referential/domain validation. Do not introduce unrestricted agents or a premature LangGraph dependency. Version prompt templates, structured reasoning decisions, and execution metadata.

Qwen3 4B quantized is the development model. Qwen3 8B quantized is the preferred primary candidate, subject to pilot qualification. Qwen3-Embedding-0.6B is the versioned embedding candidate with an initial 1,024-dimensional representation and controlled reindexing. Ollama is local-first; external APIs are optional and require approved budget, data, and provider controls. Candidate model versions are not frozen or qualified.

## Retrieval and reasoning

Use deterministic applicability and diversification, semantic/structured/bounded graph retrieval, transparent ranking, context coverage, and hard incompatibility checks. Model outputs present competing measurable predictions as supported, contradicted, unknown, or inapplicable, using current evidence. Historical evidence proposes hypotheses and cannot establish current root cause alone. Start with interpretable statistical processing and deterministic prioritization; defer learned ranking, advanced causal discovery, and probabilistic information-gain optimization. No retraining or autonomous trust escalation.

## Budgets and validation

CPU-first, one concurrent request, and 2,048–4,096-token development contexts are planning constraints. Final context, output, tool, and deadline budgets must be set by validation; deadlines win. Validate on development/validation data, then freeze model, prompts, retrieval, and configuration before held-out evaluation. No silent fallback or post-freeze model changes. Measure runtime, memory, throughput, and quality before qualification; none is currently measured.

Retrieved content is untrusted. Keep credentials inaccessible, redact sensitive data, test adversarial inputs, and apply independent semantic and authorization checks. AI cannot authorize or directly execute a fault.
