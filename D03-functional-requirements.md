# D03 — Functional Requirements

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D01–D02

| ID | Requirement | Acceptance evidence |
|---|---|---|
| FR-001 | Create a uniquely identified task run | ID, timestamps, owner, policy versions |
| FR-002 | Classify task risk and required approvals | Classification record and negative tests |
| FR-003 | Plan tasks and dependencies | Valid plan schema; cycle detection |
| FR-004 | Delegate only within role/tool authority | Authorization tests and audit events |
| FR-005 | Validate inputs and outputs against versioned schemas | Contract test results |
| FR-006 | Track state transitions and terminal states | State-machine tests |
| FR-007 | Enforce model/tool/context/time/cost budgets | Budget telemetry and kill-switch test |
| FR-008 | Retry only retryable failures | Error-policy tests |
| FR-009 | Pause for human approval | Resume/reject/expire tests |
| FR-010 | Verify completion independently | Validator result and evidence link |
| FR-011 | Emit trace, metrics, logs, and evidence manifest | Trace completeness test |
| FR-012 | Cancel and recover safely | Cancellation and recovery tests |

All requirements must map to `DES-*`, `TEST-*`, and where applicable `EVAL-*` identifiers.
