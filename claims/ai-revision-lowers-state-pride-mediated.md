---
type: claim
title: "Revising an AI-generated draft lowers teachers' state pride, partially through reduced psychological ownership"
description: "Revising an AI-generated draft lowers teachers' state pride, partially through reduced psychological ownership"
id: ai-revision-lowers-state-pride-mediated
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: ma-2026
    resource: "https://doi.org/10.3390/bs16112080"
    title: "Ma, X., Chen, Z., & Fan, M. (2026). The Hidden Psychological Cost of Educational AI: Associations Between AI Involvement, Teachers' Pride, and Meaningfulness at Work. Behavioral Sciences. https://doi.org/10.3390/bs16112080"
    author: "Ma, X., Chen, Z., & Fan, M."
    q: 3
    i: 3
    kind: causal
    rigour: 2
  - id: ma-2026-2
    resource: "https://doi.org/10.3390/bs16112080"
    title: "Ma, X., Chen, Z., & Fan, M. (2026). The Hidden Psychological Cost of Educational AI: Associations Between AI Involvement, Teachers' Pride, and Meaningfulness at Work. Behavioral Sciences. https://doi.org/10.3390/bs16112080"
    author: "Ma, X., Chen, Z., & Fan, M."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Revising an AI-generated draft lowers teachers' state pride, partially through reduced psychological ownership

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` AI-assisted teachers reported significantly lower state pride than No-AI teachers (d = 1.14). [→ Ma 2026](#ma-2026)
`q3 i?` Psychological ownership partially mediated the condition-to-pride effect (indirect effect = −0.549, 95% Boot CI [−0.918, −0.252]); the direct effect remained significant (d = 0.42). [→ Ma 2026 (2)](#ma-2026-2)

## Evidence

### Ma 2026

Ma, X., Chen, Z., & Fan, M. (2026). The Hidden Psychological Cost of Educational AI: Associations Between AI Involvement, Teachers' Pride, and Meaningfulness at Work. Behavioral Sciences. https://doi.org/10.3390/bs16112080

`q3 · i3` · `causal · r2`

Study 1 experiment tested the total effect of condition on state pride (Tracy & Robins measure, α = 0.74) immediately after task completion. The AI-Assisted condition reported significantly lower pride, "Cohen's d = 1.14, 95% CI [0.72, 1.55]".

> "AI-assisted teachers reported significantly lower state pride than No-AI teachers (b = −0.869, SE = 0.152, t = −5.717, p < 0.001, 95% CI [−1.171, −0.567]), with a large effect size, Cohen's d = 1.14, 95% CI [0.72, 1.55]"

### Ma 2026 (2)

Ma, X., Chen, Z., & Fan, M. (2026). The Hidden Psychological Cost of Educational AI: Associations Between AI Involvement, Teachers' Pride, and Meaningfulness at Work. Behavioral Sciences. https://doi.org/10.3390/bs16112080

`q3 · i?` · `causal · r2`

PROCESS Model 4 with 5000 bootstrap samples tested experimental mediation. Ownership partially mediated: the indirect effect was −0.549 and the direct effect remained significant (b = −0.320, p = 0.049, d = 0.42), "suggesting additional unmeasured pathways may also contribute".

> "the indirect effect of experimental condition on state pride through psychological ownership was significant and negative (Effect = −0.549, Boot SE = 0.173, Boot 95% CI [−0.918, −0.252])"

## Discussion
Problems in the article itself, found on checking this page against it: Study 2's Johnson-Neyman result contradicts its simple slopes: the effect is said to be significant for calling above 1.36, yet at calling = 2.00 it is non-significant (b = 0.027, p = 0.685). A model-comparison statistic is also printed as a placeholder ('[X]'). No claim rests on either.

## Learner Variables
- [Achievement Emotions](../learner-variables/achievement-emotions.md) — outcome: measured as an outcome of the instruction studied

## Related Claims
- [Habitual AI involvement is indirectly associated with lower work meaningfulness through lower psychological ownership (time-lagged)](ai-involvement-lower-work-meaningfulness.md) — related
- [Revising an AI-generated draft causally lowers teachers' psychological ownership of the instructional product compared with independent creation](ai-revision-lowers-ownership-experiment.md) — related
- [Career calling amplifies the negative effect of AI-assisted revision on psychological ownership and on the indirect path to state pride](calling-amplifies-ai-ownership-cost-task.md) — related
