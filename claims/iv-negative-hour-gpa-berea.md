---
type: claim
title: Instrumental variables estimates indicate an additional work hour lowers first-semester grade point average by .162
description: Instrumental variables estimates indicate an additional work hour lowers first-semester grade point average by .162
id: iv-negative-hour-gpa-berea
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2000
sources:
  - id: stinebrickner-2000
    title: Stinebrickner 2000
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: stinebrickner-2000-2
    title: Stinebrickner 2000 (2)
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: stinebrickner-2000-3
    title: Stinebrickner 2000 (3)
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Instrumental variables estimates indicate an additional work hour lowers first-semester grade point average by .162

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 3 causal `r2` · `q2`
> **Currency** · newest study 2000 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Two-stage least squares using first-year job assignment as instruments shows an additional hour of work lowers semester GPA by .162, statistically significant at the .001 level. [→ Stinebrickner 2000 (2)](#stinebrickner-2000-2)
`q2 i?` First-year job assignment strongly predicts hours worked, satisfying the relevance condition for the instrument. [→ Stinebrickner 2000](#stinebrickner-2000)
`q2 i?` A survey of 311 first-year students found the median student studies approximately 2.0 hours a day, which the authors use to judge the estimated effect plausible. [→ Stinebrickner 2000 (3)](#stinebrickner-2000-3)

## Evidence

### Stinebrickner 2000

Stinebrickner, Todd R.; Stinebrickner, Ralph (2000): Working during school and academic performance, Research Report, No. 2000-9, The University of Western Ontario, Department of Economics, London (Ontario). https://hdl.handle.net/10419/70361

`q2 · i?` · `causal · r2`

First-stage regression of first-semester weekly hours on job-assignment indicators and observable characteristics in the Berea administrative data; the null that the job coefficients are jointly zero is 'overwhelmingly rejected with an F statistic of 25.840'.

> "As a result, the null hypothesis that the coefficients on the job indicators are jointly zero is overwhelmingly rejected with an F statistic of 25.840."

### Stinebrickner 2000 (2)

Stinebrickner, Todd R.; Stinebrickner, Ralph (2000): Working during school and academic performance, Research Report, No. 2000-9, The University of Western Ontario, Department of Economics, London (Ontario). https://hdl.handle.net/10419/70361

`q2 · i?` · `causal · r2`

Two-stage least squares using first-year job assignment as instruments for weekly hours, estimated on first-semester GPA in the Berea data; one additional work hour 'lowers the person's semester grade point average by .162', significant at the .001 level.

> "The effect is quantitatively large and statistically significant at a .001 level of significance. In particular, increasing the amount that a person works by one hour lowers the person's semester grade point average by .162."

### Stinebrickner 2000 (3)

Stinebrickner, Todd R.; Stinebrickner, Ralph (2000): Working during school and academic performance, Research Report, No. 2000-9, The University of Western Ontario, Department of Economics, London (Ontario). https://hdl.handle.net/10419/70361

`q2 · i?` · `causal · r2`

Time-use survey of 311 current first-year students at Berea; 'the median student studies approximately 2.0 hours a day', which the authors use to argue the estimated grade effect is plausible.

> "To provide some evidence regarding the plausibility of this result, we surveyed 311 current first-year students and found that the median student studies approximately 2.0 hours a day."

## Discussion


## Related Claims
- [Fixed effects estimates showed no change in academic performance from pre-test to post-test alongside additional work hours, in one group with no comparison group](fixed-effects-null-hours-grades-berea.md) — reports the opposite
- [First-year students assigned to jobs with higher average work hours tend to fare worse academically](higher-hours-jobs-lower-grades-berea.md) — related
- [Indirect checks support instrument validity: ACT scores are balanced across first-year jobs and a test statistic of .949 does not reject the null](job-assignment-instrument-validity-berea.md) — related
- [OLS estimates show that Berea College students who work more hours receive higher grade point averages](ols-positive-hours-grades-berea.md) — related
- [Hours-grade estimates within each assigned first-year job are all positive, which the authors attribute to motivation-driven selection](within-job-ols-positive-motivation-berea.md) — related
- [Age of school entry is endogenous: OLS estimates are negative, while instrumental variable estimation switches the sign from negative to positive](school-entry-age-endogenous-ols-negative-iv-positive.md) — related
- [Instrumental-variable estimates found no evidence that tutoring affected term grades, though the experiment was underpowered for grade effects](tutoring-no-grade-effect-underpowered.md) — related
