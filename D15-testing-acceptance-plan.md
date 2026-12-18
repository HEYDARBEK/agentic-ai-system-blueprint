# D15 — Testing and Acceptance Plan

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D03–D14

## Test layers

Unit tests for policy and schemas; contract tests for agents/tools; state-machine tests; integration tests for adapters; end-to-end workflow tests; failure-injection tests; security/abuse tests; performance and cost tests; regression tests; and human acceptance tests.

## Release gates

No critical contract, authorization, data-isolation, evidence, or kill-switch failure. All changed requirements have passing tests. Quality, latency, reliability, and cost remain within the project profile. Known limitations and residual risks are documented.

## Traceability

`REQ → DESIGN → IMPLEMENTATION → TEST → RESULT → EVIDENCE`. Missing links are release findings.
