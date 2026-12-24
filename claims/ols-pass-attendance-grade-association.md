---
type: claim
title: OLS estimates associate one hour of PASS attendance with a 0.07 increase in standardized grades, with no evidence of selection on observables into participation
description: OLS estimates associate one hour of PASS attendance with a 0.07 increase in standardized grades, with no evidence of selection on observables into participation
id: ols-pass-attendance-grade-association
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: weak
newest_evidence: 2016
sources:
  - id: paloyo-et-al-2016
    resource: "http://www.uow.edu.au/~siminski/PASS_research.pdf"
    title: "Alfredo R. Paloyo, Sally Rogan, Peter Siminski. (2016). The Effect of Supplemental Instruction on Academic Performance: An Encouragement Design Experiment. IZA Discussion Paper No. 9696. http://www.uow.edu.au/~siminski/PASS_research.pdf"
    author: Alfredo R. Paloyo, Sally Rogan, Peter Siminski
    q: 3
    i: 0
    kind: causal
    rigour: 2
  - id: paloyo-et-al-2016-2
    resource: "http://www.uow.edu.au/~siminski/PASS_research.pdf"
    title: "Alfredo R. Paloyo, Sally Rogan, Peter Siminski. (2016). The Effect of Supplemental Instruction on Academic Performance: An Encouragement Design Experiment. IZA Discussion Paper No. 9696. http://www.uow.edu.au/~siminski/PASS_research.pdf"
    author: Alfredo R. Paloyo, Sally Rogan, Peter Siminski
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# OLS estimates associate one hour of PASS attendance with a 0.07 increase in standardized grades, with no evidence of selection on observables into participation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i0` negligible
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i0` OLS estimates associate one hour of PASS attendance with a 0.07 increase in standardized grades, with small standard errors. [→ Paloyo et al. 2016](#paloyo-et-al-2016)
`q3 i?` OLS coefficients on PASS attendance did not change with the inclusion of detailed controls, showing no evidence of positive or negative selection on observables into participation. [→ Paloyo et al. 2016 (2)](#paloyo-et-al-2016-2)

## Evidence

### Paloyo et al. 2016

Alfredo R. Paloyo, Sally Rogan, Peter Siminski. (2016). The Effect of Supplemental Instruction on Academic Performance: An Encouragement Design Experiment. IZA Discussion Paper No. 9696. http://www.uow.edu.au/~siminski/PASS_research.pdf

`q3 · i0` · `causal · r2`

OLS regressions of standardized final grades on PASS attendance in the experiment's estimation sample, with and without controls. One hour of attendance "is associated with a 0.07 increase in standardized grades"; this is an associational estimate that does not account for self-selection on unobservables.

> "In both specifications, one hour of PASS attendance is associated with a 0.07 increase in standardized grades associated with small standard errors."

### Paloyo et al. 2016 (2)

Alfredo R. Paloyo, Sally Rogan, Peter Siminski. (2016). The Effect of Supplemental Instruction on Academic Performance: An Encouragement Design Experiment. IZA Discussion Paper No. 9696. http://www.uow.edu.au/~siminski/PASS_research.pdf

`q3 · i?` · `causal · r2`

Specification check comparing OLS coefficients with and without detailed controls in the same sample. The article reports no evidence of positive (or negative) "selection on observables into participation into PASS".

> "Since the coefficients on PASS at- tendance do not change with the inclusion of very detailed control variables, there is no evi- dence of positive (or negative) selection on observables into participation into PASS."

## Discussion

## Related Claims

- [Drop-in one-to-one tutorial attendees improved P1X-to-P1Y marks while the class average declined](drop-in-tutorials-improve-p1y-marks.md) — the general claim this finding bears on, with the studies behind it
- [One hour of PASS attendance raises standardized grades by an imprecise instrumental-variable estimate of 0.065 standard deviations, which is not statistically significant](iv-pass-hour-grade-effect-not-significant.md) — related
- [Hours-grade estimates within each assigned first-year job are all positive, which the authors attribute to motivation-driven selection](within-job-ols-positive-motivation-berea.md) — related
