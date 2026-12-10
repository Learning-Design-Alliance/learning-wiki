---
type: claim
title: A tuned exponential moving average criterion can imitate LogisticHMM decisions, but its parameters lack clear interpretation
description: A tuned exponential moving average criterion can imitate LogisticHMM decisions, but its parameters lack clear interpretation
id: ema-imitates-logistichmm-parameters-opaque
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2017
recheck_by: 2020
sources:
  - id: pelánek-2017
    resource: "https://doi.org/10.1007/978-3-319-93843-1_33"
    title: "Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33"
    author: Radek Pelánek
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: pelánek-2017-2
    resource: "https://doi.org/10.1007/978-3-319-93843-1_33"
    title: "Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33"
    author: Radek Pelánek
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# A tuned exponential moving average criterion can imitate LogisticHMM decisions, but its parameters lack clear interpretation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q1`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` In experiments with simulated data, tuning the EMA parameters α and T lets the EMA approach imitate LogisticHMM mastery decisions, with decision correlations often over 0.9. [→ Pelánek 2017](#pelanek-2017)
`q1 i?` The optimal EMA discounting parameter α depends on the requested degree of mastery, the level of uncertainty, and the expected speed of learning, so EMA parameters are not easily interpreted. [→ Pelánek 2017 (2)](#pelanek-2017-2)

## Evidence

### Pelánek 2017

Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33

`q1 · i?` · `theoretical · r3`

Simulation experiments with tuned EMA parameters: EMA decisions 'quite well imitate the LogisticHMM', with the correlation of decisions 'often over 0.9'. This is agreement between criteria, not an effect size on learning, so no impact value is claimed.

> "Results of experiments with simulated data suggest that by tuning these parameters the EMA approach can quite well imitate the LogisticHMM – the correlation of their decisions is often over 0.9."

### Pelánek 2017 (2)

Radek Pelánek. (2017). Conceptual Issues in Mastery Criteria: Differentiating Uncertainty and Degrees of Knowledge. https://doi.org/10.1007/978-3-319-93843-1_33

`q1 · i?` · `theoretical · r3`

Analysis of the EMA update rule in the simulated-data experiments: the 'optimal value of α depends' on the requested mastery degree, the level of uncertainty, and the expected speed of learning.

> "the optimal value of α depends not just on both the requested degree of mastery and level of uncertainty, but also on the the expected speed of learning"

## Discussion


## Related Claims
- [The exponential moving average method achieves slightly better mastery decisions than N consecutive correct on simulated data, with the largest gains for slow-learning logistic scenarios.](ema-slightly-better-than-ncc.md) — related
- [The extended EMA mastery criterion works in stable fashion across a wide range of exercises and domains in the Umíme system.](extended-ema-robust-across-exercises.md) — related
- [Even with ground-truth parameters and perfectly matching data, BKT brings no significant improvement over the N consecutive correct mastery criterion](bkt-no-significant-improvement-over-ncc.md) — related
- [For mastery decisions, the choice whether to use response times is more consequential than the choice whether to use a learner model.](response-times-more-consequential-than-model-choice.md) — related
- [Commonly used mastery thresholds conflate the degree of achieved knowledge with the uncertainty of the knowledge estimate](mastery-threshold-conflates-knowledge-and-uncertainty.md) — related
