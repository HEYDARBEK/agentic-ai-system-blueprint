# D05 — System Architecture

**Version:** 0.1.0 · **Status:** Reference architecture · **Depends on:** D01–D04

## Logical components

1. **Ingress and policy gate:** authenticates request, classifies risk, assigns budget.
2. **Orchestrator:** creates plan, schedules tasks, enforces dependencies and stop rules.
3. **Agent runtime:** executes role contracts through model and tool adapters.
4. **Tool gateway:** authorizes, validates, rate-limits, and audits side effects.
5. **State store:** persists task state, checkpoints, approvals, and recovery data.
6. **Context service:** selects, redacts, compacts, and records provenance.
7. **Validator/evaluator:** independently checks schemas, tests, claims, and quality.
8. **Evidence store:** stores manifests and artifact references.
9. **Telemetry plane:** emits traces, metrics, logs, cost, and policy events.

## Trust boundaries

User input, retrieved content, model output, tool output, and external systems are untrusted until validated. Authorization is enforced outside the model. Secrets do not enter prompts or ordinary telemetry.

## Adapter rule

Provider, model, framework, vector store, queue, and telemetry implementations are replaceable adapters. Core contracts use stable neutral concepts: task, role, capability, policy, state, evidence, and approval.

## Architecture acceptance

All D03/D04 requirements map to components and flows; every side effect crosses the tool gateway; every run has durable state and correlation; failure paths and degraded modes are documented.
