---
type: claim
title: Piecewise linear interpolation underestimates achievement gaps in simulated censored-data scenarios
description: Piecewise linear interpolation underestimates achievement gaps in simulated censored-data scenarios
id: pli-underestimates-gaps-simulation
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2012
recheck_by: 2015
sources:
  - id: ho-2012
    resource: "https://doi.org/10.3102/1076998611411918"
    title: "Ho, Andrew D. and Sean F. Reardon. (2012). Estimating Achievement Gaps from Test Scores Reported in Ordinal \"Proficiency\" Categories. Journal of Educational and Behavioral Statistics 37(4):489-517. https://doi.org/10.3102/1076998611411918"
    author: Ho, Andrew D. and Sean F. Reardon
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# Piecewise linear interpolation underestimates achievement gaps in simulated censored-data scenarios

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In simulations with three cut scores, the PLI approach is the most biased of the six candidate estimators, underestimating the full gap by almost 10% as the mean difference between distributions increases. [→ Ho 2012](#ho-2012)

## Evidence

### Ho 2012

Ho, Andrew D. and Sean F. Reardon. (2012). Estimating Achievement Gaps from Test Scores Reported in Ordinal "Proficiency" Categories. Journal of Educational and Behavioral Statistics 37(4):489-517. https://doi.org/10.3102/1076998611411918

`q2 · i?` · `theoretical · r3`

Monte Carlo simulation comparing six estimation approaches across normal, unequal-variance, and lognormal generating scenarios with three cut scores. In the equal-variance normal scenario the article reports that 'the PLI approach is the most biased, underestimating the full gap by almost 10%' as mean differences grow.

> "As the mean difference increases, the PLI approach is the most biased, underestimating the full gap by almost 10%."

## Discussion


## Related Claims
- [ADTPAC gap estimates degrade under variance differences and skewness between groups](adtpac-bias-variance-skewness.md) — related
- [ANS, ROCFIT, and PTFIT recover full-distribution gaps with very small positive bias under respectively skewed lognormal scenarios](ans-rocfit-ptfit-small-bias-recovery.md) — related
- [Censored-data gap recovery is best when cut scores are central with respect to the mixture of both distributions](central-cut-scores-best-recovery.md) — related
