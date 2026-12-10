---
type: claim
title: A morning English class raises English GPA but has no effect on English CST scores
description: A morning English class raises English GPA but has no effect on English CST scores
id: morning-english-class-gpa-not-cst
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
newest_evidence: 2016
sources:
  - id: pope-2016
    resource: "https://doi.org/10.1162/REST_a_00525"
    title: "Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525"
    author: Nolan G. Pope
    q: 2
    i: "?"
    kind: associational
    rigour: 3
  - id: pope-2016-2
    resource: "https://doi.org/10.1162/REST_a_00525"
    title: "Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525"
    author: Nolan G. Pope
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# A morning English class raises English GPA but has no effect on English CST scores

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r3` · `q2`
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Having English in the morning rather than the afternoon increases English GPA by 0.032 in the first-differenced specification, about half the size of the math GPA effect. [→ Pope 2016](#pope-2016)
`q2 i?` Morning versus afternoon English class shows no effect on English CST scores. [→ Pope 2016 (2)](#pope-2016-2)

## Evidence

### Pope 2016

Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525

`q2 · i?` · `associational · r3`

LAUSD panel estimates for English GPA under both specifications; the differenced estimate is "0.032 (0.006)". The article notes these estimates are about half the size of the math GPA effect and somewhat volatile, though all statistically significant.

> "Estimates of the effect of having a morning rather than afternoon English class on English GPA for equations (1) and (2) are 0.044 (0.005) and 0.032 (0.006), respectively."

### Pope 2016 (2)

Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525

`q2 · i?` · `causal · r2`

Null result for English CST scores in the same LAUSD panel under both specifications; equivalence was not tested, and figure 1 shows the English CST morning effect essentially 0 in all years.

> "The models from equations (1) and (2) find no effect of morning versus afternoon class on English CST scores."

## Discussion


## Related Claims
- [About a third of the morning math effect persists over the next three years before fading, while the English GPA effect shows no persistence](morning-effect-persistence-three-years.md) — related
- [Given a school start time, a morning math class raises math GPA and math CST scores relative to an afternoon math class](morning-math-class-raises-gpa-cst.md) — related
- [Falsification tests support a causal reading of the math and English CST morning effects but reveal residual selection in English GPA](time-of-day-falsification-selection-checks.md) — related
- [Morning-class estimates are statistically indistinguishable from baseline among students with few absences, giving weak evidence against an attendance mechanism](low-absence-subsample-attendance-robustness.md) — related
- [The time-of-day effect shows no consistent pattern across gender, parental education, prior achievement, or grade level](time-of-day-effect-no-subgroup-differences.md) — related
