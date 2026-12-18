# References and freshness notes

The blueprint treats the following as external evidence, not as permanent truth. Updated 2026-12-18.

## Governance, Risk & Security Standards
- NIST AI RMF 1.0: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10 — stable risk-management framing (Govern, Map, Measure, Manage).
- NIST Generative AI Profile (AI 600-1): https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence — lifecycle-oriented GenAI risk guidance.
- OWASP Top 10 for LLM Applications 2025: https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf — unbounded consumption and excessive agency risks.
- OWASP Top 10 for Agentic Applications (ASI01–ASI10:2026): https://genai.owasp.org/2026/09/01/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors/ — agentic threat taxonomy mapped in D14.
- Microsoft Agent Governance Toolkit: https://github.com/microsoft/agent-governance-toolkit — open-source reference architecture mapping OPA/Cedar runtime controls to OWASP ASI01–ASI10 and NIST AI RMF.
- OWASP Agentic Evidence Project: https://github.com/OWASP/Agentic-Evidence — provenance and incident evidence schema patterns.

## Evaluation, Harness & Observability Ecosystem
- DeepEval (Confident AI): https://github.com/confident-ai/deepeval — pytest-style LLM and agentic evaluation metrics.
- Promptfoo: https://github.com/promptfoo/promptfoo — declarative YAML regression testing and adversarial red-teaming.
- Inspect AI (UK AISI): https://github.com/UKGovernmentBEIS/inspect_ai — modular dataset/solver/scorer harness with sandboxed execution.
- Langfuse: https://github.com/langfuse/langfuse — open-source LLM observability, tracing, and dataset curation.
- OpenTelemetry Semantic Conventions (GenAI): https://opentelemetry.io/docs/specs/semconv/ — standard trace/metric/log naming.
- LangGraph Persistence Reference: https://langchain-ai.github.io/langgraph/reference/ — non-normative reference for interrupts, checkpoints, and resumability.

## Provider Pricing (Time-Sensitive)
- OpenAI API pricing: https://developers.openai.com/api/docs/pricing
- Anthropic pricing: https://www.anthropic.com/pricing

## Stable versus time-sensitive

Stable: explicit contracts, least privilege, independent verification, bounded retries/budgets, traceability, and evidence-backed acceptance. Time-sensitive: prices, model names/capabilities, provider terms, framework APIs, published risk rankings, and regulatory status. The latter require a dated source, owner, review date, and ADR if they affect architecture or procurement.
