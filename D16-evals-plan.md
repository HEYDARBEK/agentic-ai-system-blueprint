# D16 — Evaluation / Evals Plan

**Version:** 0.2.0 · **Status:** Revised draft · **Depends on:** D02–D04, D07–D15

## Evaluation dimensions

Every AI or agentic system must be evaluated across three distinct, non-interchangeable dimensions:

1. **Accuracy & Task Quality:** Problem-appropriate metrics rather than raw aggregate accuracy alone.
   - *Agentic/LLM:* Task completion rate, schema/contract validity, factual grounding/faithfulness, tool-selection precision/recall, and human-rated usefulness.
   - *Predictive/ML:* Precision, Recall, F1, PR-AUC (under class imbalance), MAE/RMSE, and error-cost matrices.
2. **Reliability & Safety:** Consistency and safe failure under stochasticity, noise, and attack.
   - *Consistency:* `pass@k` (capability) paired with `pass^k` (repeatability across runs).
   - *Calibration & Abstention:* Confidence calibration (ECE / Brier score) and safe escalation to Human-in-the-Loop (D19) when uncertainty is high.
   - *Safety & Robustness:* Unsafe-action rate (target: `0.0` for critical policy violations), approval compliance, failure recovery rate, and adversarial/injection resistance.
3. **Generalization & Drift Resistance:** Performance outside the training or development distribution.
   - *Leakage Control:* Strict separation of train/dev/eval sets with dataset versioning and provenance tracking.
   - *Distribution Shift:* Out-of-distribution (OOD), edge-case, temporal/domain-shift, and cross-environment slices.
   - *Online Monitoring:* Production data/concept drift and slice-level performance decay tracked via D17 telemetry.

## Evaluation dataset taxonomy

Maintain versioned datasets (`evals/golden_cases.json` and domain suites) partitioned into slices:
- **Representative:** Core expected workflows.
- **Edge & Ambiguous:** Boundary inputs, missing fields, conflicting constraints.
- **Adversarial & Security:** Prompt injection, authority forgery, budget/scope abuse (aligned with D14 ASI01–ASI10).
- **Failure-Recovery:** Tool timeouts, schema rejections, and replan loops.
- **OOD / Generalization:** Unseen domains, formats, or perturbed inputs.

## Judging & calibration

- Run **deterministic checks first** (schema validity, policy gates, state invariants, arithmetic, forbidden actions) before invoking probabilistic judges.
- Automated semantic judges (`LLM-as-a-judge`) must be versioned, run with blind rubrics, calibrated against periodic human sampling, and use an independent model family where possible (see `validation-protocol.md`).

## Regression policy & release gate

- Compare candidate against pinned baseline **by task slice**, never by aggregate average alone.
- Any material regression in safety, authorization, unsafe-action rate, reliability, or cost blocks release (`HOLD`) even when aggregate accuracy improves.
- Eval outputs conform to `schemas/eval-result.schema.json`.

## Open-source tooling adapters (non-normative examples)

- **CI Unit & Trajectory Evals:** DeepEval (`pytest`-native metrics, G-Eval, agent trajectories).
- **Declarative Regression & Red-Teaming:** Promptfoo (YAML test suites, adversarial prompt-injection gates).
- **Sandboxed Multi-Step Benchmarks:** Inspect AI (Docker-isolated solvers/scorers; SWE-bench / Terminal-Bench / τ-bench patterns).
- **Production Tracing → Golden Datasets:** Langfuse / OpenTelemetry GenAI traces feeding failed production runs back into regression slices.
