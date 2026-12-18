# D01 — System Charter

**Version:** 0.2.0 · **Status:** Draft for review · **Owner:** System sponsor / architecture owner

## 1. Purpose

Define the durable engineering standard for building agentic AI systems that are useful, testable, observable, secure, cost-bounded, and governable. The blueprint covers single-agent, tool-using, workflow, and multi-agent systems. It is not an implementation guide for Hermes or any single vendor.

## 2. Problem statement

Agentic systems combine probabilistic model behavior with tools, delegation, state, memory, external data, and side effects. Without explicit contracts and controls, they can misinterpret goals, exceed authority, produce unverifiable claims, loop, leak data, incur uncontrolled spend, or appear complete without satisfying acceptance criteria.

## 3. Vision and objectives

Create a reusable engineering baseline that selects the minimum sufficient architecture for each problem and makes behavior auditable. Objectives: explicit requirements; role/task/output contracts; controlled orchestration; least privilege; bounded retries and budgets; independent verification; regression evaluation; traceable decisions; human approval for material risk; and evidence-backed delivery.

## 4. Scope

**In scope:** requirements, architecture, ADRs, orchestration, agent roles, schemas, state, routing, context, errors, security, testing, evals, observability, cost modeling, evidence, human approval, and roadmap.

**Out of scope:** prescribing a provider/framework, guaranteeing model correctness, replacing domain/legal/security review, or assuming full autonomy is desirable.

## 5. Governing principles

1. Requirements before architecture.
2. Minimum sufficient complexity; multi-agent design requires measurable justification.
3. Every agent, tool, state transition, and output has an explicit contract.
4. Completion is a claim supported by acceptance evidence.
5. Independent verification is required for consequential outputs.
6. Least privilege, explicit identity, and bounded side effects.
7. Human approval for irreversible, high-impact, or externally committing actions.
8. Fail closed where risk is material; retries are finite, classified, and idempotent.
9. Observability is designed with privacy minimization, not added after deployment.
10. Quality, latency, reliability, and cost are jointly optimized.
11. Stable abstractions are separated from provider/framework adapters.
12. Unknowns, assumptions, and stale claims remain visible.

## 6. Reference operating model

`request → classify risk → plan/workflow → execute bounded steps → validate outputs → request approval if required → commit side effects → emit evidence`

Every run has a correlation ID, task ID, policy/version identifiers, budget, terminal state, and evidence manifest. Model output is untrusted input to downstream systems. Tools enforce authorization independently of prompts.

## 7. Success measures

Each project instantiates targets for: task success, contract validity, factual/semantic quality, unsafe-action rate, recovery rate, p95 latency, cost per successful task, budget-exceeded rate, trace completeness, approval compliance, and regression delta. No universal numeric threshold is assumed; thresholds belong in D04/D15/D16 and must be justified by risk.

## 8. Governance and change control

The sponsor owns purpose and risk appetite; the architecture owner owns design coherence; security/privacy owners approve relevant controls; QA/evals owners approve evidence; operators own runtime response. Material changes require an ADR, impact analysis, updated tests/evals, and a versioned release note. A claim cannot be upgraded from “observed” to “accepted” without evidence.

## 9. Cross-cutting cost control

Cost is a first-class non-functional requirement. Each run has an estimated and actual budget covering model input/output, tool calls, retrieval/embedding, storage, compute, observability, human review, retries, and failed work. Controls include model routing, context minimization, caching where safe, batch/offline execution, rate/concurrency limits, per-run ceilings, anomaly alerts, and kill switches. Current prices are never embedded as timeless assumptions.

## 10. Assumptions

- The first reference implementation is software-engineering work (plan, edit, test, review, deliver).
- Hermes may host an adapter, but all contracts remain portable.
- Documentation is Markdown-first with machine-readable schemas added where useful.
- Risk tiers and numerical thresholds are project-specific.
- External prices and framework capabilities are time-sensitive and must be revalidated.

## 11. Open questions

Risk taxonomy and initial risk tier; data residency and retention; target SLOs; approval matrix; allowed side-effect classes; benchmark task set; telemetry redaction policy; selected implementation environment; and procurement constraints.

## 12. Acceptance criteria

D01 is ready for approval when scope and exclusions are accepted; principles are testable; responsibilities and change control are named; cost, security, evidence, and human approval are first-class; assumptions are explicit; and every remaining decision has an owner or a planned decision point.

## 13. Change log

- 0.2.0 (2026-10-29): strengthened governance, cost, evidence, risk, observability, and portability; added stable/time-sensitive distinction.
- 0.1.0: initial charter draft from the referenced conversation.
