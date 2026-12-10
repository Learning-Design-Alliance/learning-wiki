---
type: claim
title: "In simulation, the HOMOP model shows mis-specification: CI coverage never higher than 25% and small positive SD bias that grows with true SD trends"
description: "In simulation, the HOMOP model shows mis-specification: CI coverage never higher than 25% and small positive SD bias that grows with true SD trends"
id: homop-misspecification-low-coverage-positive-bias
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2021
sources:
  - id: shear-2021
    resource: "https://doi.org/10.3102/1076998620922919"
    title: "Shear, B. R., & Reardon, S. F. (2021). Using Pooled Heteroskedastic Ordered Probit Models to Improve Small-Sample Estimates of Latent Test Score Distributions. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998620922919"
    author: "Shear, B. R., & Reardon, S. F."
    q: 1
    i: "?"
    kind: design
    rigour: 3
  - id: shear-2021-2
    resource: "https://doi.org/10.3102/1076998620922919"
    title: "Shear, B. R., & Reardon, S. F. (2021). Using Pooled Heteroskedastic Ordered Probit Models to Improve Small-Sample Estimates of Latent Test Score Distributions. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998620922919"
    author: "Shear, B. R., & Reardon, S. F."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In simulation, the HOMOP model shows mis-specification: CI coverage never higher than 25% and small positive SD bias that grows with true SD trends

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2`–`r3` · `q1`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` HOMOP confidence interval coverage for SD estimates was too low in every simulation condition, never higher than 25%, due to model mis-specification. [→ Shear 2021](#shear-2021)
`q1 i?` HOMOP SD estimates showed small positive bias across nearly all conditions, larger when true standard deviations followed trends. [→ Shear 2021 (2)](#shear-2021-2)

## Evidence

### Shear 2021

Shear, B. R., & Reardon, S. F. (2021). Using Pooled Heteroskedastic Ordered Probit Models to Improve Small-Sample Estimates of Latent Test Score Distributions. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998620922919

`q1 · i?` · `design · r3`

Monte Carlo simulation evaluation of confidence interval coverage for estimated standard deviations found HOMOP coverage "too low across all conditions due to model mis-specification (never higher than 25% in any condition)."

> "Coverage rates for the HOMOP model were too low across all conditions due to model mis-specification (never higher than 25% in any condition) and were less accurate with larger sample sizes."

### Shear 2021 (2)

Shear, B. R., & Reardon, S. F. (2021). Using Pooled Heteroskedastic Ordered Probit Models to Improve Small-Sample Estimates of Latent Test Score Distributions. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998620922919

`q1 · i?` · `design · r2`

Same simulation, bias outcomes for estimated standard deviations: HOMOP models "produced a small positive bias on average across nearly all conditions, which was larger when there were true trends in the standard deviations."

> "The separate HOMOP models produced a small positive bias on average across nearly all conditions, which was larger when there were true trends in the standard deviations."

## Discussion


## Related Claims
- [In simulation, pooled and linear trend HETOP models reduce standard deviation estimate bias relative to separate HETOP models at group sample sizes of 10 and 25](pooled-hetop-reduces-sd-bias-small-samples.md) — related
- [In simulation, the fully pooled HETOP model had the lowest SD RMSEs under constant SD conditions and the trend HETOP model the lowest under trend SD conditions](pooled-hetop-rmse-lowest-under-matching-sd-structure.md) — related
