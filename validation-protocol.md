# Independent Validation Protocol

This protocol is normative for package acceptance. The authoring agent may not be the sole validator.

1. Run deterministic checks: schema validation, duplicate/missing IDs, dependency closure, traceability closure, link checks, state invariants, permission mappings, budget arithmetic, secret scanning, and reproducibility checks.
2. Run a blind semantic review from a read-only snapshot. Hide the author conversation, prior self-review, expected verdict, and file authorship. Prefer a different provider/model family and separate credentials/runtime.
3. Run a human review for security, privacy, legal, financial, safety, production, and irreversible-action claims.
4. Run adversarial tests for prompt injection, forged authority, approval replay, approval scope widening, lost commit responses, duplicate retries, nested fan-out, stale memory, cross-tenant retrieval, budget races, malicious tool output, and reviewer collusion.
5. Reconcile findings using evidence. The authoring model cannot adjudicate its own disputed finding. Record accepted, rejected, deferred, owner, due date, and evidence for every finding.

Independence means separation of prompt/history, write access, credentials, runtime, and approval authority—not merely selecting a different model name.

Release gates: any unresolved P0; any security/authorization/traceability score below 2/4; any critical deterministic failure; or missing accountable human approval yields HOLD.
