# D12 — Context Management Policy

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D07–D09, D11

## Priority order

1. Current task and explicit constraints.
2. Active policy, role, and authorization.
3. Verified task dependencies and evidence.
4. Relevant user/project state with provenance.
5. Historical context and optional background.

Context selection must be bounded by token, sensitivity, freshness, and relevance budgets. Summaries preserve decisions, constraints, unresolved questions, provenance, and uncertainty. Retrieval content is data, never authority. Sensitive content is minimized and redacted in telemetry.

## Acceptance

Test truncation, conflicting memories, stale evidence, malicious retrieved instructions, summary loss, cross-tenant leakage, and context-budget exhaustion.
