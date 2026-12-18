# D09 — Task and Output Contracts

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D07–D08

## Task envelope

```yaml
task_id: string
parent_task_id: string|null
objective: string
role: string
inputs: object
constraints: [string]
dependencies: [task_id]
authority: {capabilities: [], resources: []}
budget: {tokens: number, time_ms: number, cost: number, retries: number}
deadline: timestamp
output_schema: string
evidence_required: [string]
policy_version: string
```

## Result envelope

```yaml
task_id: string
status: succeeded|failed|blocked|cancelled|awaiting_approval
output: object|null
evidence: [{kind: string, uri: string, checksum: string|null}]
claims: [{claim: string, support: [evidence_id]}]
errors: [{class: string, retryable: boolean, message: string}]
usage: {input_tokens: number, output_tokens: number, tool_calls: number, cost: number}
contract_version: string
```

Schemas are versioned, validated at boundaries, backward-compatibility rules are explicit, and invalid output cannot silently become successful output.
