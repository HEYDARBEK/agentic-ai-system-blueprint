# Master Documentation Plan

**Version:** 0.4.0 · **Status:** Implementation-ready reference draft (deterministic validator & traceability closed)

| ID | Document | Depends on | Acceptance focus |
|---|---|---|---|
| D01 | System Charter | — | Scope, principles, governance, assumptions approved |
| D02 | Product Requirements | D01 | Users, use cases, priorities, outcomes |
| D03 | Functional Requirements | D01–D02 | Unique, testable behaviors and failure paths |
| D04 | Non-Functional Requirements | D01–D02 | Measurable quality, cost, latency, reliability, security targets |
| D05 | System Architecture | D01–D04 | Components, boundaries, data/control flows, adapters |
| D06 | Architecture Decision Records | D01–D05 | Alternatives, rationale, consequences, status |
| D07 | Orchestration Specification | D03, D05–D06 | Delegation, parallelism, budgets, stop conditions |
| D08 | Agent Role Contracts | D03, D05, D07 | Responsibilities, authority, inputs/outputs, prohibitions |
| D09 | Task and Output Contracts | D07–D08 | Versioned schemas, validation, evidence, errors |
| D10 | Workflow and State Machine | D07–D09 | Legal transitions, cancellation, timeout, recovery |
| D11 | Model and Tool Routing | D04–D08 | Capability routing, fallback, cost/latency policy |
| D12 | Context Management | D07–D09, D11 | Selection, compaction, provenance, loss controls |
| D13 | Error and Retry Policy | D07, D09–D11 | Error classes, finite retries, idempotency, escalation |
| D14 | Security and Permission Model | D03–D05, D07–D11 | Threat model, identity, least privilege, isolation, audit |
| D15 | Testing and Acceptance | D03–D14 | Requirement-to-test traceability and release gates |
| D16 | Evaluation / Evals Plan | D02–D04, D07–D15 | Datasets, metrics, human/automated judging, regression |
| D17 | Observability and Logging | D05, D07–D14 | Trace completeness, redaction, cost/latency/error telemetry |
| D18 | Evidence and Delivery Standard | D09, D15–D17 | Manifest, claims, artifacts, known limitations |
| D19 | Human Approval Policy | D03, D07, D10, D13–D14 | Risk tiers, approval points, rejection/rollback |
| D20 | Implementation Roadmap | D01–D19 | Sequenced milestones, owners, exit criteria, rollback |
| D21 | Operational Command Surface | D07–D20 | Typed commands, parameters, profiles, permissions, outputs, evidence |

## Required traceability

Use stable IDs: `REQ-* → DES-* → CONTRACT-* → TEST-* → EVAL-* → EVID-*`. Every production claim must resolve to evidence. Every tool permission must resolve to a role, task, risk decision, and test. Every budget target must resolve to a measurement query and alert.

The normative seed registry is `traceability-registry.yaml`. It is intentionally incomplete; package release is blocked until every applicable PRD/FR/NFR item is closed. CI must reject duplicate IDs, unresolved references, missing evidence, and stale source records.

Package maturity states are `skeleton`, `design-complete`, `implementation-ready`, `pilot-validated`, and `production-approved`. This package is not implementation-ready or production-approved.

## Common document template

Header; purpose/scope; dependencies; definitions; assumptions; requirements and IDs; decisions; controls; acceptance criteria; risks; open questions; references; change log. Mark statements as `normative`, `assumption`, `example`, or `time-sensitive`.

## Production gates

No production-like autonomy before D14 and D19 are approved. No release claim before D15–D18 evidence exists. Re-run impacted tests/evals after model, prompt, tool, routing, context, policy, or framework changes.
