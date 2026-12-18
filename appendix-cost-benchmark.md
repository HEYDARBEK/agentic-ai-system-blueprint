# Appendix — Dated Cost Benchmark and Modeling Template

**Benchmark date:** 2026-10-29 · **Currency:** USD unless stated otherwise · **Status:** Template, not a quote

## Method

Record provider, model/service, region, API mode, input tokens, cached input, output tokens, tool calls, retrieval/embedding units, storage/compute, observability, human review, retries, and taxes/commitments separately. Use both unit cost and cost per successful task. Capture the source URL and retrieval date for every rate.

`run_cost = model + tools + retrieval + storage/compute + telemetry + human_review + retry_waste`

`cost_per_success = total_cost / successful_tasks`

`expected_monthly = runs × run_cost + fixed_platform_costs + review_capacity_cost`

## Required controls

Per-task estimate; hard ceiling; concurrency/rate limit; retry budget; model fallback policy; cache policy; alert threshold; anomaly owner; kill switch; and post-run reconciliation of estimated versus billed cost.

## Benchmark table

| Field | Value |
|---|---|
| Provider/model | TBD |
| Standard input / cached input / output rate per 1M tokens | TBD — source/date required |
| Batch or async discount | TBD |
| Tool/search/file/container charges | TBD |
| Embedding/retrieval/storage charges | TBD |
| Region/data-residency uplift | TBD |
| Sample task mix | input/output tokens, tool calls, retries |
| Quality pass rate | measured |
| p50/p95 latency | measured |
| Cost per run / successful task | measured |
| Monthly volume scenarios | low / expected / high |

## Interpretation rule

Do not select a model on unit price alone. Compare quality-adjusted cost, tail latency, failure/retry waste, context/cache behavior, operational controls, data handling, and switching cost. Prices and model availability are time-sensitive; refresh before procurement and record the delta in an ADR.
