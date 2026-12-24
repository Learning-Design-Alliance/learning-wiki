---
type: claim
title: "Persistent students who asked for more than one answer-giving hint while leaving some problems without hints were more often stuck in unproductive persistence than persistent students overall"
description: "Persistent students who asked for more than one answer-giving hint while leaving some problems without hints were more often stuck in unproductive persistence than persistent students overall"
id: two-types-wheel-spinning-students-assistments
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
sources:
  - id: kai-2018
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210"
    title: "Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker (2018). Decision Tree Modeling of Wheel-Spinning and Productive Persistence in Skill Builders. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210"
    author: Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: kai-2018-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210"
    title: "Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker (2018). Decision Tree Modeling of Wheel-Spinning and Productive Persistence in Skill Builders. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210"
    author: Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Persistent students who asked for more than one answer-giving hint while leaving some problems without hints were more often stuck in unproductive persistence than persistent students overall

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Among ASSISTments students who had worked 10 or more problems in a set, those who asked for no hints on at least one problem but for more than one bottom-out hint (the one that gives the answer) within 8 problems were wheel-spinning in 89.07% of cases as the report prints it, against 76.6% of all persistent cases. [→ Kai 2018](#kai-2018)
`q2 i?` The report's second group, with no hints on at least one problem, at most one bottom-out hint and little variation in the time between problems (standard deviation of 2.53 days or less), was wheel-spinning in 77.85% of cases as printed, about the same as persistent cases overall, so this combination does not single out students at higher risk. [→ Kai 2018 (2)](#kai-2018-2)

## Evidence

### Kai 2018

Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker (2018). Decision Tree Modeling of Wheel-Spinning and Productive Persistence in Skill Builders. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210

`q2 · i?` · `associational · r2`

Analysis of the top nodes of the J48 decision tree over 8,948 persistent student-problem set pairs; Table 3 reports 2544 out of 2856 student-problem set pairs (89.07%) with this combination labeled wheel-spinning. The tree printed in Appendix C lists 2,544 pairs in this branch with 312 misclassified, which gives 87.7%, so the table appears to have added the errors to the total. The same tree shows wheel-spinning in 343 of the 355 pairs where students asked for a hint on every problem, so skipping hints was not itself a sign of higher risk. Associations in log data only; the authors call for randomised trials.

> "The first feature combination indicates that students are likely to be wheel-spinning when they do not request any hints in at least one problem within the problem set but request more bottom-out hints in the last 8 problems within the sequence of 10."

### Kai 2018 (2)

Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker (2018). Decision Tree Modeling of Wheel-Spinning and Productive Persistence in Skill Builders. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210

`q2 · i?` · `associational · r2`

Second top-node feature combination in the J48 tree; Table 4 reports 5027 out of 6457 student-problem set pairs (77.85%) labeled wheel-spinning, a lower probability than the first combination and close to the 76.6% rate among all 8,948 persistent pairs.

> "even when the maximum number of bottom-out hint requests is 1 or 0, students can still wheel-spin if they do not request any hints in at least one problem and the standard deviation value of the amount of time since the current problem set was last seen is less than or equal to 2.53 days."

## Discussion


## Learner Variables
- [Motivation](../learner-variables/motivation.md) — predictor: learners who differ on it differ in outcomes

## Related Claims
- [Not requesting any hints in at least one problem is related to greater wheel-spinning, consistent with help avoidance](hint-avoidance-related-greater-wheel-spinning.md) — a broader claim this one bears on
- [A decision tree built on tutoring log data distinguished unproductive from productive persistence in online maths practice only modestly better than chance](j48-model-distinguishes-wheel-spinning-productive-persistence.md) — related
- [Little variation in the time between practice problems was weakly associated with unproductive persistence in online maths practice](short-consistent-delays-associated-wheel-spinning.md) — related
