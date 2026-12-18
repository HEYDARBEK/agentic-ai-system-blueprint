# D10 — Workflow and State Machine

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D07–D09

## States

`created → classified → planned → ready → running → validating → awaiting_approval → committing → succeeded`

Operational states also include `retrying`, `reconciling`, `compensating`, `rejected`, `approval_expired`, and `degraded`. Terminal alternatives are `failed`, `blocked`, `cancelled`, `expired`, `rolled_back`, and `rejected`.

## Transition rules

Transitions require a valid actor, precondition, timestamp, reason, monotonic event sequence, optimistic-concurrency version, and trace event. `running → committing` requires validation success and a server-side authorization decision. `awaiting_approval → committing` requires valid, unexpired approval bound to an exact-scope hash and policy version. Unknown commit outcomes enter `reconciling`; compensation is used only when explicitly supported. Cancellation is idempotent; in-flight side effects must be reconciled.

## Acceptance

Test every legal transition, illegal transition, duplicate event, crash/restart, timeout, approval expiry, partial commit, and recovery path.
