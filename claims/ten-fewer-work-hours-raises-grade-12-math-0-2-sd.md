---
type: claim
id: ten-fewer-work-hours-raises-grade-12-math-0-2-sd
title: "Working 10 fewer hours a week during the school year would raise twelfth graders' math scores by about 0.2 standard deviations, by an estimate that uses state child labor laws"
description: "Working 10 fewer hours a week during the school year would raise twelfth graders' math scores by about 0.2 standard deviations, by an estimate that uses state child labor laws"
status: review
generated:
  by: claude/unspecified
  at: 2026-12-31
evidence_strength: moderate
newest_evidence: 2003
sources:
  - id: tyler-2003
    resource: "https://doi.org/10.1086/345562"
    title: "Tyler, J. H. (2003). Using state child labor laws to identify the effect of school-year work on high school achievement. *Journal of Labor Economics, 21*(2), 381–408. [doi:10.1086/345562](https://doi.org/10.1086/345562)"
    author: Tyler, J. H.
    q: 2
    i: 1
    n: 9,252
    kind: causal
    rigour: 2
---

# Working 10 fewer hours a week during the school year would raise twelfth graders' math scores by about 0.2 standard deviations, by an estimate that uses state child labor laws

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2` · `i1` small · n=9,252
> **Currency** · newest study 2003 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i1` The instrumental variables estimate is a gain of about 0.2 standard deviations in math for 10 fewer hours of work a week. [→ Tyler 2003](#tyler-2003)
`q2 i0` An ordinary regression, which cannot separate work from who chooses to work, gives about 0.03 standard deviations. [→ Tyler 2003](#tyler-2003)

## Evidence

### Tyler 2003

Tyler, J. H. (2003). Using state child labor laws to identify the effect of school-year work on high school achievement. *Journal of Labor Economics, 21*(2), 381–408. [doi:10.1086/345562](https://doi.org/10.1086/345562)

`q2 · instrumental variables on national survey data` · `i1 · 0.20 SD in math for 10 fewer hours a week` · `n=9,252` · `causal · r2`

Read in full. The data are from US students in the National Education Longitudinal Study who were in twelfth grade in 1992, had math scores in tenth and twelfth grade, and were still in school. Tyler used differences between states in child labor laws to separate the effect of work from the kind of student who works. Ten fewer hours a week went with 1.9 more points in math (0.2 of a standard deviation) and 2.7 more in reading. An ordinary regression on the same students gave only 0.03 of a standard deviation. When each state's own average was taken out, the math estimate stayed the same (−0.20 points an hour) but was no longer reliable (standard error 0.15), and the reading estimate fell to −0.12 (standard error 0.21).

> "Both OLS and IV estimates indicate that school-year work negatively affects academic achievement in the twelfth grade."

## Discussion
The larger estimate depends on the laws affecting scores only through hours worked. Tyler supports this by showing that the laws did not predict the hours of 18- to 20-year-olds, whom they do not cover. It speaks for students whose hours respond to the law, in 1992. Students from families with low incomes were more likely to work over 20 hours a week, so for a designer long working hours are a limit on study time to plan around, not a failing of the student.

A later study of the same survey, comparing changes over time in matched students, found no reliable effect of part-time work on math or reading (see [the null estimates](did-null-grade12-attainment.md)).

## Related Claims
- [Conditional difference-in-differences estimates show no statistically significant effect of twelfth-grade part-time work on math or reading scores](did-null-grade12-attainment.md)
- [Adverse effects of student employment on educational attainment appear mainly when students work intensively, with thresholds from eight to 25 hours per week](adverse-effects-when-student-work-intensive.md)
- [Previous research finds no consensus on whether student employment improves or worsens school performance](no-consensus-student-employment-performance.md)
- [Student employment has a non-positive effect on educational outcomes across the reviewed literature](student-employment-non-positive-educational-outcomes.md)
- [Twelfth graders' math scores fall steadily with weekly work hours from 1 to 33, with no sign that harm begins only after 20 hours](no-safe-hours-threshold-school-year-work-math.md)
