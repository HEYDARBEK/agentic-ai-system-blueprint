# D18 — Evidence and Delivery Standard

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D09, D15–D17

## Delivery manifest

Every delivery includes request/task IDs, scope, summary of changes, artifacts and checksums, tests and results, eval slice and baseline, trace links, cost/latency summary, approvals, known limitations, residual risks, and rollback instructions.

## Claim levels

`Proposed` = design only; `Observed` = run evidence exists; `Verified` = independent check passed; `Accepted` = release gate and owner approval passed. Do not use stronger language than the evidence supports.

## Acceptance

A reviewer can reproduce the claim from the manifest without relying on an agent’s narrative alone.
