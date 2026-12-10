---
type: claim
title: Given a school start time, a morning math class raises math GPA and math CST scores relative to an afternoon math class
description: Given a school start time, a morning math class raises math GPA and math CST scores relative to an afternoon math class
id: morning-math-class-raises-gpa-cst
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2016
sources:
  - id: pope-2016
    resource: "https://doi.org/10.1162/REST_a_00525"
    title: "Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525"
    author: Nolan G. Pope
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: pope-2016-2
    resource: "https://doi.org/10.1162/REST_a_00525"
    title: "Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525"
    author: Nolan G. Pope
    q: 2
    i: 0
    kind: causal
    rigour: 2
  - id: pope-2016-3
    resource: "https://doi.org/10.1162/REST_a_00525"
    title: "Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525"
    author: Nolan G. Pope
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Given a school start time, a morning math class raises math GPA and math CST scores relative to an afternoon math class

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r2` · `q2` · `i0` negligible
> **Currency** · newest study 2016 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Having math in period 1 or 2 instead of period 5 or 6 increases math GPA by 0.072 points in the first-differenced specification. [→ Pope 2016](#pope-2016)
`q2 i0` A morning math class increases math CST scores by 0.021 standard deviations, an effect the author benchmarks as equivalent to raising teacher quality by one-fourth of a standard deviation. [→ Pope 2016](#pope-2016)
`q2 i?` Per-period estimates show math GPA effects just above 0.06 GPA points in the first two periods, decreasing to statistically indistinguishable from 0 in the last two periods. [→ Pope 2016 (3)](#pope-2016-3)

## Evidence

### Pope 2016

Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525

`q2 · i?` · `causal · r2`

First-differenced panel estimates (equation 2) from LAUSD student-level data, estimated within teacher, class type, and student. The coefficient is "0.072 (0.006) for math GPA and 0.021 (0.003) for math CST scores", with classroom-clustered standard errors.

> "The coefficient on Morningi,0 from equation (2) is 0.072 (0.006) for math GPA and 0.021 (0.003) for math CST scores."

### Pope 2016 (2)

Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525

`q2 · i0` · `causal · r2`

Full-controls specification (equation 1) of the same LAUSD panel; the author benchmarks the "0.024 standard deviation increase in math CST scores" against teacher-quality and gender-gap magnitudes from prior literature.

> "Additionally, a 0.024 standard deviation increase in math CST scores is equivalent to the increase in standardized test scores associated with increasing a student's teacher quality by a quarter of a standard deviation (Rockoff, 2004)."

### Pope 2016 (3)

Nolan G. Pope. (2016). How the Time of Day Affects Productivity: Evidence from School Schedules. The Review of Economics and Statistics 98(1). https://doi.org/10.1162/REST_a_00525

`q2 · i?` · `causal · r2`

Figure 2 plots equation (2) estimates with a dummy variable for each period, period 6 normalized to 0. "The effect sizes are just above 0.06 GPA points in the first two periods" and fade to null by periods 5 and 6.

> "In panel a, math GPA is higher in the morning than the afternoon. The effect sizes are just above 0.06 GPA points in the first two periods and decrease to being statistically indistinguishable from 0 in the last two periods."

## Discussion


## Related Claims
- [Morning-class estimates are statistically indistinguishable from baseline among students with few absences, giving weak evidence against an attendance mechanism](low-absence-subsample-attendance-robustness.md) — related
- [About a third of the morning math effect persists over the next three years before fading, while the English GPA effect shows no persistence](morning-effect-persistence-three-years.md) — related
- [A morning English class raises English GPA but has no effect on English CST scores](morning-english-class-gpa-not-cst.md) — related
- [Falsification tests support a causal reading of the math and English CST morning effects but reveal residual selection in English GPA](time-of-day-falsification-selection-checks.md) — related
- [The time-of-day effect shows no consistent pattern across gender, parental education, prior achievement, or grade level](time-of-day-effect-no-subgroup-differences.md) — related
