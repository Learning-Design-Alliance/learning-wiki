---
type: claim
title: In simulation, pooled and linear trend HETOP models reduce standard deviation estimate bias relative to separate HETOP models at group sample sizes of 10 and 25
description: In simulation, pooled and linear trend HETOP models reduce standard deviation estimate bias relative to separate HETOP models at group sample sizes of 10 and 25
id: pooled-hetop-reduces-sd-bias-small-samples
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2021
recheck_by: 2024
sources:
  - id: shear-2021
    resource: "https://doi.org/10.3102/1076998620922919"
    title: "Shear, B. R., & Reardon, S. F. (2021). Using Pooled Heteroskedastic Ordered Probit Models to Improve Small-Sample Estimates of Latent Test Score Distributions. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998620922919"
    author: "Shear, B. R., & Reardon, S. F."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In simulation, pooled and linear trend HETOP models reduce standard deviation estimate bias relative to separate HETOP models at group sample sizes of 10 and 25

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` In the Monte Carlo simulation, the fully pooled and linear trend HETOP models showed reduced standard deviation estimate bias relative to separate HETOP models when group sample sizes were 10 or 25. [→ Shear 2021](#shear-2021)

## Evidence

### Shear 2021

Shear, B. R., & Reardon, S. F. (2021). Using Pooled Heteroskedastic Ordered Probit Models to Improve Small-Sample Estimates of Latent Test Score Distributions. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998620922919

`q1 · i?` · `design · r2`

Monte Carlo simulation comparing fully pooled, linear trend, separate HETOP, and HOMOP models across group sample sizes and cut score locations: at small samples, "there was a reduction in bias for the fully pooled and linear trend models relative to the separate HETOP models."

> "With n ¼ 10 and n ¼ 25, there was a reduction in bias for the fully pooled and linear trend models relative to the separate HETOP models."

## Discussion


## Related Claims
- [In simulation, the HOMOP model shows mis-specification: CI coverage never higher than 25% and small positive SD bias that grows with true SD trends](homop-misspecification-low-coverage-positive-bias.md) — related
- [In simulation, efficiency ratios of separate versus pooled HETOP models approach p (the number of pooled grades), and trend model efficiency gains are greatest in middle grades](pooled-hetop-efficiency-ratio-approaches-number-of-grades.md) — related
- [In simulation, the fully pooled HETOP model had the lowest SD RMSEs under constant SD conditions and the trend HETOP model the lowest under trend SD conditions](pooled-hetop-rmse-lowest-under-matching-sd-structure.md) — related
- [Low CI coverage for the log OR under small samples stems from bias persisting while CIs shorten as the number of studies increases](log-or-coverage-bias-shortened-cis.md) — related
