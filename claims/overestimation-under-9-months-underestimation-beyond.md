---
type: claim
title: "Prognostic errors are direction-dependent: survival is overestimated for patients surviving under 9 months and underestimated for those surviving longer"
description: "Prognostic errors are direction-dependent: survival is overestimated for patients surviving under 9 months and underestimated for those surviving longer"
id: overestimation-under-9-months-underestimation-beyond
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-07
evidence_strength: weak
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: kupf-irma-2024
    resource: "https://doi.org/10.1136/bmjopen-2023-081661"
    title: "Kupf Irma, Thanner Gabriele, Gerken Michael, Crispin Alexander, Braess Jan. (2024). How accurate is clinical prognostication by oncologists during routine practice in a general hospital and can it be improved by a specific prognosis training programme: a prospective interventional study. BMJ Open. https://doi.org/10.1136/bmjopen-2023-081661"
    author: Kupf Irma, Thanner Gabriele, Gerken Michael, Crispin Alexander, Braess Jan
    q: 3
    i: "?"
    kind: causal
    rigour: 1
---

# Prognostic errors are direction-dependent: survival is overestimated for patients surviving under 9 months and underestimated for those surviving longer

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q3`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Up to 9 months of real survival, 78.7% of estimates lay above the perfect-prediction diagonal (overestimation); after 9 months, 69.0% lay below it (underestimation). [→ Kupf Irma 2024](#kupf-irma-2024)

## Evidence

### Kupf Irma 2024

Kupf Irma, Thanner Gabriele, Gerken Michael, Crispin Alexander, Braess Jan. (2024). How accurate is clinical prognostication by oncologists during routine practice in a general hospital and can it be improved by a specific prognosis training programme: a prospective interventional study. BMJ Open. https://doi.org/10.1136/bmjopen-2023-081661

`q3 · i?` · `causal · r1`

Dot-plot analysis (figure 1C) of estimated versus real survival in the prospective cohort; the article describes these as tendencies, with printed proportions and no effect size or test.

> "Up to a real survival of 9 months, we observed a tendency towards overestimation (671/853 (78.7%) above the diagonal of 'perfect prediction'). After 9 months, there is a tendency towards underestimation (451/653 (69.0%))"

## Discussion


## Related Claims
- [Collective probabilistic estimates calibrated with real group survival: higher predicted survival likelihoods correlated with higher actual survival (p<0.0001)](collective-prognostic-estimates-track-group-survival.md) — related
- [Long-term prognostication (clinician prediction of survival) was poor at 25.9% accurate and could not be significantly improved by the training programme](cps-long-term-prognostication-poor-and-untrainable.md) — related
- [Estimation errors for partner AI use are directionally biased for specific task types at t2 but not at t3](task-type-directional-bias-partner-ai-estimates.md) — related
- [In simulations, multi-armed bandit assignment overestimated effect sizes for normally distributed rewards, proportionally more so for smaller true effects](mab-overestimates-effect-sizes.md) — related
- [Physicians are reported to be reluctant to make prognostic predictions and discuss objective prognostic estimates with patients only 15% of the time](physicians-reluctant-discuss-prognosis-15-percent.md) — related
- [Machine coding shows a systematic offset dependent on the measured prevalence EC, which can be calibrated with a best-fit function S(EC)](systematic-offset-function-of-ec-calibration.md) — related
