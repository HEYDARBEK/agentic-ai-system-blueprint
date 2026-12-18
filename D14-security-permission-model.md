# D14 — Security and Permission Model

**Version:** 0.2.0 · **Status:** Revised draft · **Depends on:** D03–D05, D07–D11

## Controls

- Authenticate users, agents, tools, services, and approval actors.
- Authorize by role, capability, resource, operation, data class, and risk tier outside the model (deterministic policy engine such as OPA/Rego or Cedar).
- Apply least privilege, short-lived credentials, isolation (container/WASM/micro-VM sandboxes), network restrictions, and secret redaction.
- Treat prompts, retrieved content, tool results, and model outputs as untrusted input.
- Validate output against versioned schemas before downstream interpretation or execution.
- Log policy decisions and side effects in tamper-evident (hash-chained) audit logs without logging unnecessary sensitive content.
- Enforce circuit breakers, budget ceilings, and kill switches against denial-of-wallet and cascading loops.

## OWASP Top 10 for Agentic Applications (ASI01–ASI10:2026) Control Matrix

| OWASP ID | Risk Category | Blueprint Control & Mapping |
|---|---|---|
| **ASI01** | Agent Goal Hijack | Untrusted input isolation, deterministic policy gate (D05), adversarial injection evals (D16). |
| **ASI02** | Tool Misuse & Exploitation | Tool gateway allowlisting, JSON Schema parameter validation (`schemas/`), side-effect boundary (D05/D09). |
| **ASI03** | Identity & Privilege Abuse | Explicit agent role identity (D08), short-lived scoped tokens, zero-trust RBAC, dual-control T3 approvals (D19). |
| **ASI04** | Agentic Supply Chain | Version-pinned prompts/tools/schemas, SHA-256 artifact manifests (D18), AI-SBOM verification. |
| **ASI05** | Unexpected Code Execution | Ephemeral sandboxed execution, static checks blocking unsafe dynamic execution (`eval`/`pickle`/unscoped shell). |
| **ASI06** | Memory & Context Poisoning | Context provenance tracking, redaction, and integrity checks before retrieval injection (D12). |
| **ASI07** | Insecure Inter-Agent Comm. | Signed/validated task envelopes (`task-envelope.schema.json`), explicit delegation authority bounds (D07/D08). |
| **ASI08** | Cascading Agent Failures | Finite classified retries, idempotency keys, circuit breakers, and per-run budget ceilings (D13/D07). |
| **ASI09** | Human-Agent Trust Exploitation | Action-bound, scope-hashed, single-use, expiring human approvals (`approval-record.schema.json`, D19). |
| **ASI10** | Rogue Agents | Continuous behavioral telemetry, anomaly alerts, and automated session quarantine/kill switch (D17/D10). |

## Acceptance

Security review includes abuse cases, permission bypass tests, indirect-injection tests, secret-exposure tests, tenant isolation, audit completeness, and incident response rehearsal. All ASI01–ASI10 controls must have corresponding deterministic or adversarial test coverage before pilot promotion.
