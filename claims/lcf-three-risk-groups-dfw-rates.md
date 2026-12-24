---
type: claim
title: "Grouping introductory psychology students with a latent class forest on background and prior-achievement data gave three groups with D, F or withdrawal rates of 28%, 12% and 6%, a wider spread than three other clustering methods gave"
description: "Grouping introductory psychology students with a latent class forest on background and prior-achievement data gave three groups with D, F or withdrawal rates of 28%, 12% and 6%, a wider spread than three other clustering methods gave"
id: lcf-three-risk-groups-dfw-rates
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-08
evidence_strength: moderate
newest_evidence: 2019
recheck_by: 2022
sources:
  - id: pelaez-2019
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/283"
    title: "Pelaez, K., Levine, R. A., Guarcello, M., Laumakis, M., & Fan, J. (2019). Using a Latent Class Forest to Identify At-Risk Students in Higher Education. Journal of Educational Data Mining, 11(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/283"
    author: "Pelaez, K., Levine, R. A., Guarcello, M., Laumakis, M., & Fan, J."
    q: 1
    i: "?"
    kind: associational
    rigour: 1
---

# Grouping introductory psychology students with a latent class forest on background and prior-achievement data gave three groups with D, F or withdrawal rates of 28%, 12% and 6%, a wider spread than three other clustering methods gave

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r1` · `q1`
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2022**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` A latent class forest (LCF) applied to 2,188 students in one university course gave groups in which 28% (of 677), 12% (of 816) and 6% (of 695) earned a D or F or withdrew (DFW). On the same data the spread was 15%, 11% and 8% with k-means, and 16%, 15% and 14% and 18%, 13% and 11% with two mixture-model methods. [→ Pelaez 2019](#pelaez-2019)

## Evidence

### Pelaez 2019

Pelaez, K., Levine, R. A., Guarcello, M., Laumakis, M., & Fan, J. (2019). Using a Latent Class Forest to Identify At-Risk Students in Higher Education. Journal of Educational Data Mining, 11(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/283

`q1 · i?` · `associational · r1`

Application of the LCF algorithm to records of 2,188 PSY 101 students from three semesters at San Diego State University, using demographic, admissions and academic data from before the course. Chi-squared tests compared each group's DFW proportion with the rest of the class (printed p = 0.004 for the high group, 0.066 for the mid and 0.077 for the low, so only the high group differed reliably). The article reports "a High category with the highest DFW percentage of 28%". The groups were not tried on a later class, and the method used the course outcome when measuring how far apart students were, so the spread is likely to be smaller for new students. The choice of three groups came from administrators' preference; some indices favoured two.

> "We identified a High category with the highest DFW percentage of 28%, a Mid category with a DFW percentage of 12%, and a Low category with a DFW percentage of 6%."

## Discussion


## Related Claims
- [Among introductory psychology students, those who chose to attend Supplemental Instruction had fewer D, F or withdrawal grades in the highest-risk group (19% against 31%), while differences in the mid- and low-risk groups were not statistically reliable](si-benefit-highest-risk-group.md) — related
- [In an online introductory statistics course, the model automatically identified four distinct learner profiles without a prespecified cluster count](four-learner-profiles-coursekata-statistics.md) — related
