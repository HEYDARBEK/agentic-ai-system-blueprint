# D20 — Implementation Roadmap

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D01–D19

## Milestones

1. **Profile and charter:** approve D01, risk tier, data classes, SLOs, budgets, owners.
2. **Requirements and architecture:** complete D02–D06 and review adapters/boundaries.
3. **Control plane:** implement D07–D10, D14, D19; prove authorization, state, pause, cancel.
4. **Resilience and economics:** implement D11–D13 and cost attribution; run failure/budget tests.
5. **Quality and evidence:** complete D15–D18; establish benchmark and release gates.
6. **Read-only pilot:** compare simplest architecture with multi-agent alternative; record ADR.
7. **Reversible pilot:** add scoped side effects with approvals, rollback, and incident rehearsal.
8. **Operational release:** define SLOs, on-call, review cadence, refresh time-sensitive sources.

## Exit criteria

Each milestone has passing tests, linked evidence, known limitations, owner sign-off, and rollback/stop conditions. Any critical security, authorization, data-isolation, evidence, or budget-control failure blocks promotion.

## Ongoing work

Version prompts, models, tools, policies, schemas, eval data, and framework adapters. Review incidents, cost anomalies, regression results, and external source freshness on a defined cadence.
