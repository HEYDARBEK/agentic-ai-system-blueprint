# D06 — Architecture Decision Records

**Version:** 0.1.0 · **Status:** Template and initial decisions · **Depends on:** D01–D05

## ADR-001 — Minimum sufficient complexity

**Status:** Accepted · **Decision:** Start with the simplest architecture that satisfies requirements; add agents only for measurable capability, isolation, or reliability benefit. **Consequences:** Lower coordination cost; some tasks may remain single-agent.

## ADR-002 — Adapter-based portability

**Status:** Accepted · **Decision:** Keep provider/framework integrations at boundaries. **Consequences:** More interface work; lower switching and testing cost.

## ADR-003 — External authorization

**Status:** Accepted · **Decision:** Tool gateway, not model instructions, enforces permissions. **Consequences:** Central policy implementation and audit are mandatory.

## ADR-004 — Evidence-backed completion

**Status:** Accepted · **Decision:** Completion requires independent validation and evidence manifest. **Consequences:** “Done” may be delayed or rejected.

## ADR template

ID, title, status, date, context, options, decision, rationale, consequences, risks, validation, supersedes/superseded by, owner, review date.
