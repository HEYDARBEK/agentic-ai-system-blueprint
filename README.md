# Agentic AI System Blueprint

**Package version:** 0.4.0 · **Date:** 2026-12-18 · **Status:** Implementation-ready reference blueprint (deterministic validation + eval harness included)

This is a reusable, vendor- and framework-independent engineering blueprint for agentic AI systems. It defines design contracts, orchestration policies, OWASP ASI01–ASI10 security controls, multi-dimensional evaluation (accuracy, reliability, generalization), governance, cost controls, and machine-verifiable delivery evidence. Hermes is treated only as an optional reference implementation environment.

## Package contents

- `D01-system-charter.md` — charter and governing principles.
- `D02`–`D20` — requirements, architecture, orchestration, contracts, policies, OWASP ASI01–ASI10 security matrix (`D14`), multi-dimensional evals plan (`D16`), governance, and roadmap documents.
- `D21-operational-command-surface.md` — command-layer contract and safety rules (`command-catalog.yaml`, `command-parameters.yaml`, `workflow-profiles.yaml`).
- `master-plan.md` — 21-document catalog, dependencies, acceptance criteria, and traceability model.
- `roadmap.md` — practical production-oriented implementation sequence.
- `appendix-cost-benchmark.md` — dated cost benchmark template and modeling method.
- `references.md` — authoritative standards (NIST AI RMF, OWASP ASI01–ASI10, OpenTelemetry) and open-source ecosystem references (Microsoft Agent Governance Toolkit, DeepEval, Promptfoo, Inspect AI, Langfuse).
- `traceability-registry.yaml` — complete machine-readable requirement-to-evidence registry covering `FR-001..FR-012` and `NFR-001..NFR-010`.
- `schemas/` — normative JSON Schemas (`task-envelope.schema.json`, `delivery-manifest.schema.json`, `approval-record.schema.json`, `eval-result.schema.json`).
- `evals/golden_cases.json` — versioned multi-slice golden evaluation suite (representative, edge, adversarial, failure-recovery, OOD).
- `tools/validate_blueprint.py` — zero-dependency Python deterministic validator, policy/eval harness runner, and SHA-256 evidence manifest generator.
- `validation-protocol.md` — independent validation, blind review, deterministic checks, and release gates.

## Quick start (deterministic validation & eval harness)

Run the built-in validator and golden evaluation suite using Python 3.9+ (no external packages required):

```bash
python tools/validate_blueprint.py
```

This command executes:
1. **Deterministic structural checks:** JSON Schema syntax, `FR-001..FR-012` & `NFR-001..NFR-010` traceability closure, duplicate/missing ID checks, and required document checks.
2. **Plan → Validate → Gate eval harness:** Runs all slices in `evals/golden_cases.json` through deterministic policy/schema/budget/approval gates and computes accuracy, unsafe-action rate, contract validity, and slice-level regression status.
3. **Evidence manifest emission:** Writes a schema-compliant SHA-256 manifest to `artifacts/delivery-manifest.json` and eval report to `artifacts/eval-result.json`, returning exit code `0` (`PASS`) or `1` (`HOLD`).

## How to use

1. Review and approve D01.
2. Create a project profile: use case, risk tier, data classes, latency/cost envelope, and required human approvals.
3. Produce D02–D05 before selecting a framework and record material choices in D06 ADRs.
4. Implement contracts, schemas, and policy gates before optimizing for autonomy.
5. Run `python tools/validate_blueprint.py` in CI on every change.
6. Require D15–D18 evidence plus accountable human approval before production claims.
