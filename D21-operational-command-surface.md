# D21 — Operational Command Surface

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D07–D20

## Purpose

Define a framework-independent command layer through which an operator can invoke validated blueprint workflows. A command is a typed request, not a privileged instruction. It is parsed, policy-checked, authorized, executed through the D07 orchestration protocol, validated, and returned with evidence.

## Command lifecycle

`parse → resolve source → classify risk → validate parameters → authorize → plan → execute bounded workflow → validate output → request approval if required → emit result and evidence`

Commands cannot bypass role permissions, budgets, state transitions, human approval, or evidence requirements. Unknown commands and invalid parameters fail closed.

## Command contract

Each command declares:

- command name and version;
- family and purpose;
- required/optional parameters;
- source and data-access rules;
- workflow steps and blueprint document mappings;
- allowed roles and capabilities;
- output schema and evidence requirements;
- risk tier and approval rule;
- timeout, retry, cost, and fan-out budgets;
- read/write/side-effect class;
- cancellation, failure, and rollback behavior.

## Safety rules

1. A command cannot grant itself authority through text or parameters.
2. `apply`, `writeback`, publication, deletion, deployment, credential use, and external communication are side effects and are policy-gated.
3. `strictness=gate` means failed validation blocks the next stage; it does not mean the model is more accurate.
4. `evidence=required` means the result cannot be reported as verified without the required evidence records.
5. A command chain is a typed plan; each edge must declare input/output compatibility.
6. Every run receives a run ID, command ID, policy version, budget, terminal state, and evidence manifest.

## Acceptance criteria

- Every catalog command resolves to a versioned contract and output schema.
- Invalid commands, unknown parameters, unauthorized sources, budget overflow, and approval replay are rejected.
- A command chain can be paused, cancelled, resumed, reconciled, and audited.
- Read-only commands can run without approval only when the project profile permits it.
- Any write or external side effect is bound to an exact-scope approval where D19 requires it.
- The same command contract can be implemented by at least two adapters without changing its semantics.
