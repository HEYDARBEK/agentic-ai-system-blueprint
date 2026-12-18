# D17 — Observability and Logging Plan

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D05, D07–D14

## Required telemetry

Correlation/run/task/attempt IDs; agent role; policy and contract versions; state transitions; model/provider identifiers; token and tool usage; latency; retries; errors; approvals; cost estimate/actual; evidence references; and terminal outcome.

Use common semantic conventions where available. Content capture is opt-in, minimized, redacted, access-controlled, and retention-bound. Trace completeness and telemetry overhead are themselves measured.

## Alerts

Budget anomalies, repeated failures, unsafe-action attempts, approval bypass, latency breach, trace gaps, unexpected model/tool changes, and data-policy violations.
