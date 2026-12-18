# D07 — Orchestration Specification

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D03, D05–D06

## Execution protocol

1. Normalize request and assign run ID.
2. Classify risk, capabilities, data, side effects, and budget.
3. Generate a typed plan with dependencies and stop conditions.
4. Validate plan against role, tool, policy, and budget constraints.
5. Execute sequentially or in bounded parallelism.
6. Validate each result and reconcile outputs.
7. Pause for approval where required.
8. Commit only authorized side effects; emit evidence.

## Rules

- No unbounded recursion, delegation, retries, or parallel fan-out.
- Delegation must include objective, context, constraints, output schema, deadline, and evidence requirement.
- Aggregators must preserve provenance and resolve conflicts explicitly.
- A failed validator prevents terminal success.
- Budget, policy, authorization, or safety violations terminate or escalate the run.

## Acceptance

Test sequential, parallel, dependency, cycle, timeout, cancellation, partial failure, budget exhaustion, and approval-pause scenarios.
