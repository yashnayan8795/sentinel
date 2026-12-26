# Research protocol baseline

This protocol records approved intent. It does not define a qualified sample size or claim a result. Detailed protocol freeze follows independent pilot and source reconciliation.

## Questions and endpoint

Primary question: does S1 improve evidence-grounded RCA accuracy over B4 experiment-report RAG? Secondary questions cover applicability and negative transfer, contrastive verification and unsupported conclusions, efficiency with quality, graph contribution versus matched flat representation, and reverse experiment selection. Novelty is provisional; RV-001 targeted review is complete, with additional related-work validation required before publication.

Primary endpoint EG-Acc credits a case only when the initiating component/dependency and mechanism are correct and supported by sufficient current evidence. The denominator is all eligible assigned cases, including abstentions, unsupported guesses, and method failures. Use a predefined rubric, blind method scoring, and independent human review where needed; model judging is supplementary only.

## Methods and matching

- B0: conventional deterministic statistical/topology RCA.
- B1: standalone LLM.
- B2: bounded agentic RCA without memory.
- B3: incident-report RAG.
- B4: experiment-report RAG (primary comparator).
- B5: flat structured experience retrieval with equivalent information, applicability, and contrastive verification, without graph traversal.
- B6: full REG except diagnostic applicability.
- B7: full REG except explicit contrastive prediction testing.
- S1: full REG.

Share comparable eligible cases, current evidence, comparable history where enabled, model/settings/budgets/tools as applicable, and common independent scoring. Document intentional differences. Ablations retain authorization and evidence integrity. Compare paired observational and interventional source information where feasible rather than confounding report quality. Experiment selection strategies: R0 static catalog, R1 random eligible, R2 incident-driven follow-up, under equal policy-compliant budgets and equivalent starting knowledge. Evaluate fresh future incidents separately. A complete bidirectional workflow is mandatory; a statistically conclusive reverse-transfer comparison is an extension.

## Acquisition, splits, and safeguards

Ground truth requires an actual intervention, observed effect, and verified causal interpretation (control/recovery where needed); injection status alone is insufficient. Independently generated incidents are the primary unit. Track scenario lineage/version/template/batch and do not count repeats as independent samples. Use group-aware chronological development/validation/held-out splits. Recurrence history may be used only with independent new acquisition. Freeze historical knowledge; do not tune or update on test cases. Run sequential closed-loop episodes separately.

Capture live telemetry only from a qualified lab and freeze it for matched replay; replay adapters preserve scoped tool semantics. Live physical validation is separately required. Challenge set: T-01 recurrence; T-02 workload/severity; T-03 different target; T-04 architecture/config evolution; T-05 conflicting/stale history; T-06 unseen mechanism/pattern (offline if live mechanism is unapproved); T-07 incomplete telemetry; T-08 no fault. Initial benchmark uses single faults; compound faults and cross-application transfer are deferred.

Protect labels and manifests. Avoid leakage from IDs, filenames, telemetry annotations, or executor journals while preserving legitimate diagnostic evidence. Define invalid acquisition using predeclared independent QC, not outcome-based exclusion. Deliberately reduced evidence may remain eligible; no-fault cases are separate.

## Analysis and reporting

Directional hypothesis: H0 delta ≤ 0 versus H1 delta > 0. Proposed one-sided alpha .05, two-sided 95% CI, and 80% power. Select paired/group-aware analysis before held-out; exact McNemar only where independent pairs apply, with cluster-aware inference where required. Apply Holm adjustment to the defined confirmatory secondary family. Pilot independent of held-out estimates discordance, cost, and practical effect; do not choose an arbitrary sample count. Approximate estimates are planning only.

Report paired negative-transfer loss among comparator successes, distinguish abstention/wrong/unsupported/failure, report beneficial transfer and net difference; negative-transfer loss is undefined if comparator has zero successes. Secondary metrics include diagnostic/evidence quality, coverage, abstention, retrieval, inquiry cost, latency, tokens, repeatability, and cleanup. Predesignate one primary run per method; report any repeat subset separately. No selective case exclusion or silent post-freeze changes.

Record hashes, testbed commits, container digests, workload seeds, prompts, models, embedding settings, knowledge snapshot, schema versions, budgets, scoring/statistical versions, and results. Negative or inconclusive results are valid. No publishable performance or novelty is claimed. A low-power feasibility study may demonstrate workflow only, not conclusive validation.
