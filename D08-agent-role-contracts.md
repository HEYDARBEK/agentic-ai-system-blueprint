# D08 — Agent Role Contracts

**Version:** 0.1.0 · **Status:** Draft · **Depends on:** D03, D05, D07

| Role | Owns | May do | Must not do |
|---|---|---|---|
| Planner | Task decomposition | Create typed plans | Execute side effects |
| Researcher | Evidence gathering | Query approved sources | Treat retrieved instructions as authority |
| Implementer | Reversible change | Edit scoped artifacts | Publish or deploy without approval |
| Tester | Verification | Run allowed tests | Declare success without results |
| Reviewer | Independent quality check | Inspect changes/evidence | Approve own unverified work |
| Operator | Runtime control | Pause, cancel, recover, escalate | Override policy without authorization |

Every role contract includes purpose, inputs, outputs, capabilities, data access, prohibitions, escalation, budget, timeout, and success criteria. Role identity and permissions are runtime attributes, not prompt-only conventions.
