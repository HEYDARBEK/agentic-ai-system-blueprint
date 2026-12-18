# D19 — Human Approval Policy

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D03, D07, D10, D13–D14

## Risk tiers

- **T0:** Read-only, reversible, low impact — no approval if policy allows.
- **T1:** Reversible external or repository change — review or delegated approval.
- **T2:** Sensitive data, material user impact, or broad scope — named human approval.
- **T3:** Irreversible, financial, legal, production, safety, or access-control action — explicit approval and, where required, dual control.

Approval binds actor, exact scope, proposed action, data, policy version, expiry, and evidence. Rejection, timeout, or ambiguity means no action. Approval cannot retroactively authorize an already executed side effect.

An approval record must include approval_id, authenticated approver, authentication strength, task_id, exact-scope hash, rendered action/evidence digest, policy version, issued_at, expires_at, decision, revocation status, and audit reference. T3 requires dual control with independent approvers. Approvals are single-use unless policy explicitly permits a bounded repeat with a new idempotency key. Break-glass access is exceptional, time-limited, separately audited, and reviewed by the security owner.
