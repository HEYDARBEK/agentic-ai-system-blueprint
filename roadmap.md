# Practical Roadmap

## Phase 0 — Charter and project profile

Approve D01; instantiate risk tier, data classes, SLOs, cost envelope, side-effect classes, and decision owners. Exit: signed profile and open-question register.

## Phase 1 — Requirements and architecture

Draft D02–D06. Describe a software-engineering reference flow, but keep provider/framework adapters at the edge. Exit: architecture review, ADR set, traceable requirements.

## Phase 2 — Contracts and control plane

Draft D07–D10, D14, and D19. Implement schema validation, state transitions, authorization checks, approval pauses, cancellation, and bounded budgets before adding autonomy. Exit: negative tests pass.

## Phase 3 — Routing, context, resilience

Draft D11–D13. Add capability-based routing, context budgets, idempotency, timeout/backoff, fallback, and cost anomaly controls. Exit: failure-injection and budget tests pass.

## Phase 4 — Quality and evidence

Draft D15–D18. Build a small representative benchmark, independent validators, trace correlation, redaction, cost attribution, and a delivery manifest. Exit: baseline quality/cost/reliability report.

## Phase 5 — Controlled pilot

Run read-only or reversible tasks first; compare single-agent and multi-agent variants. Promote only when quality improvement outweighs added latency, cost, and failure surface. Exit: pilot decision with ADR and rollback plan.

## Phase 6 — Operational maturity

Complete D20 and maintain all documents under version control. Revalidate time-sensitive sources, prices, provider capabilities, and framework adapters before material decisions. Review incidents, eval regressions, spend anomalies, and approval bypasses on a defined cadence.

## Suggested first reference scenario

Software change request → planner → implementer → test runner → reviewer → evidence pack. Default to read-only inspection and reversible edits; require approval for external publication, destructive changes, credential use, or production deployment.
