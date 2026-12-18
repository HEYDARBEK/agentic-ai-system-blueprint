# D11 — Model and Tool Routing Policy

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D04–D08

## Routing dimensions

Capability, quality requirement, structured-output support, context need, latency, cost, data policy, availability, and failure history.

## Policy

Route by declared capability and risk, not brand preference. Use the least capable/expensive option that meets the evaluated requirement. Escalate for ambiguity, high impact, failed validation, or insufficient capability. Fallbacks must preserve contracts, permissions, evidence, and budgets.

## Tools

Tools declare input/output schemas, side-effect class, required capability, timeout, rate limit, idempotency, data handling, and audit fields. Tool selection is policy-filtered before model selection.

## Acceptance

Replay routing decisions against a versioned matrix; measure quality-adjusted cost, latency, failure, fallback, and data-policy compliance.
