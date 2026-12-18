# D04 — Non-Functional Requirements

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D01–D02

Numeric targets are project-specific. The following are mandatory categories and measurement rules.

| ID | Category | Requirement / measurement |
|---|---|---|
| NFR-001 | Reliability | Define success, failure, recovery, and availability by risk tier |
| NFR-002 | Latency | Track p50/p95/p99 by task class and terminal outcome |
| NFR-003 | Cost | Track estimated, actual, and cost-per-successful-task |
| NFR-004 | Security | Enforce least privilege, isolation, audit, and secret minimization |
| NFR-005 | Privacy | Classify data, redact telemetry, define retention and deletion |
| NFR-006 | Scalability | Define concurrency, queue, rate, and backpressure limits |
| NFR-007 | Portability | Keep provider/framework concerns behind adapters |
| NFR-008 | Maintainability | Version prompts, schemas, policies, tools, and eval sets |
| NFR-009 | Observability | Correlate request, task, agent, tool, model, and evidence IDs |
| NFR-010 | Safety | Stop on authorization, policy, budget, or validation failure |

Each instantiated target must name an owner, query, sampling method, threshold, and escalation path.
