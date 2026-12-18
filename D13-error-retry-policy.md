# D13 — Error Handling and Retry Policy

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D07, D09–D11

| Class | Default action |
|---|---|
| Invalid input/contract | Reject and explain; no retry |
| Authorization/policy | Stop and escalate |
| Rate limit/transient provider | Bounded exponential backoff |
| Timeout | Cancel, reconcile, retry only if idempotent |
| Tool/domain failure | Classify; fallback or human escalation |
| Model quality/validation | Repair once if safe; otherwise fail/escalate |
| Budget exceeded | Stop; require explicit policy decision |
| Unknown | Fail closed and preserve diagnostics |

Retries require a unique attempt ID, idempotency key, budget decrement, and reason. Never retry irreversible side effects without reconciliation.
