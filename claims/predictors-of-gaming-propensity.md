---
type: claim
title: "Lower-performing students gamed more: lower state test scores predicted gaming, and math anxiety showed a nonlinear negative association"
description: "Lower-performing students gamed more: lower state test scores predicted gaming, and math anxiety showed a nonlinear negative association"
id: predictors-of-gaming-propensity
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: vanacore-2024
    resource: "https://osf.io/r3nf2/"
    title: "Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T. (2024). Effect of Gamification on Gamers: Evaluating Interventions for Students Who Game the System. Journal of Educational Data Mining, Volume 16, No 1. https://osf.io/r3nf2/"
    author: "Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T."
    q: 3
    i: "?"
    kind: causal
    rigour: 3
  - id: vanacore-2024-2
    resource: "https://osf.io/r3nf2/"
    title: "Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T. (2024). Effect of Gamification on Gamers: Evaluating Interventions for Students Who Game the System. Journal of Educational Data Mining, Volume 16, No 1. https://osf.io/r3nf2/"
    author: "Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T."
    q: 3
    i: "?"
    kind: causal
    rigour: 3
---

# Lower-performing students gamed more: lower state test scores predicted gaming, and math anxiety showed a nonlinear negative association

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r3` · `q3`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Vanacore 2024: no comparison group (read from the study by two models, 2026-11-29)

## Subclaims
`q3 i?` Students with lower state math test scores were more likely to game the system (γ17 = -0.32, P(< 0) = .99). [→ Vanacore 2024](#vanacore-2024)
`q3 i?` Higher math anxiety was associated with lower likelihood of gaming (γ6 = -0.18, P(< 0) = .94), with a squared term capturing the nonlinear relation. [→ Vanacore 2024 (2)](#vanacore-2024-2)

## Evidence

### Vanacore 2024

Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T. (2024). Effect of Gamification on Gamers: Evaluating Interventions for Students Who Game the System. Journal of Educational Data Mining, Volume 16, No 1. https://osf.io/r3nf2/

`q3 · i?` · `causal · r3`

Measurement submodel of the FLPS analysis (Section 5.2.1), a multilevel logistic model predicting detected gaming per clip from pretest covariates. The article reports "Students with lower scores on the math section of their state test were more likely to game the system (γ17 = -0.32, P(< 0) = .99)."

> "Students with lower scores on the math section of their state test were more likely to game the system (γ17 = -0.32, P(< 0) = .99)."

### Vanacore 2024 (2)

Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T. (2024). Effect of Gamification on Gamers: Evaluating Interventions for Students Who Game the System. Journal of Educational Data Mining, Volume 16, No 1. https://osf.io/r3nf2/

`q3 · i?` · `causal · r3`

Same measurement submodel; the article notes a nonlinear relation requiring a polynomial term, reporting "Students with higher math anxiety were also less likely to game the system (γ6 = -0.18, P(< 0) = .94)" plus a squared-anxiety coefficient (γ7 = -0.05, P(< 0) = .95).

> "Students with higher math anxiety were also less likely to game the system (γ6 = -0.18, P(< 0) = .94) than those with low math anxiety."

## Discussion


## Related Claims
- [Students' propensity to game the system is negatively associated with algebraic learning outcomes](gaming-propensity-negative-outcome-association.md) — related
- [Automated gaming-the-system detectors built with XGBoost reliably recognize gaming in both problem-solving and self-explanation steps](xgboost-gaming-detectors-decimal-point.md) — related
- [Relative delayed start is the strongest individual session-level predictor of final math scores, outperforming time on task, attendance, and gaming tendency](relative-delayed-start-strongest-predictor.md) — related
