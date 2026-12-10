---
type: claim
title: ADTPAC gap estimates degrade under variance differences and skewness between groups
description: ADTPAC gap estimates degrade under variance differences and skewness between groups
id: adtpac-bias-variance-skewness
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
    kind: design
    rigour: 2
---

# ADTPAC gap estimates degrade under variance differences and skewness between groups

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2012 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2015**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The ADTPAC approach performs poorly under variance differences and skewness, indicating that weighted averaging of transformed percentages-above-cut cannot adequately estimate the full distribution when its equal-variance respective-normal assumption fails. [→ Ho 2012](#ho-2012)

## Evidence

### Ho 2012

Ho, Andrew D. and Sean F. Reardon. (2012). Estimating Achievement Gaps from Test Scores Reported in Ordinal "Proficiency" Categories. Journal of Educational and Behavioral Statistics 37(4):489-517. https://doi.org/10.3102/1076998611411918

`q2 · i?` · `design · r2`

Simulation evidence across the unequal-variance normal and lognormal scenarios, where ADTPAC begins to show negative bias when gaps are large and its RMSD decline is 'quite apparent.' The article reports 'poor performance of ADTPAC under variance differences and skewness' in weighted averaging of transformed PACs.

> "Taking Figures 4 and 5 together, the poor performance of ADTPAC under variance differences and skewness indicates its inability to adequately estimate the full distribution through weighted averaging of transformed PACs."

## Discussion


## Related Claims
- [ANS, ROCFIT, and PTFIT recover full-distribution gaps with very small positive bias under respectively skewed lognormal scenarios](ans-rocfit-ptfit-small-bias-recovery.md) — related
- [Piecewise linear interpolation underestimates achievement gaps in simulated censored-data scenarios](pli-underestimates-gaps-simulation.md) — related
- [Censored-data gap recovery is best when cut scores are central with respect to the mixture of both distributions](central-cut-scores-best-recovery.md) — related
