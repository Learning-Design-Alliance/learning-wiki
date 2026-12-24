---
type: claim
title: "Little variation in the time between practice problems was weakly associated with unproductive persistence in online maths practice"
description: "Little variation in the time between practice problems was weakly associated with unproductive persistence in online maths practice"
id: short-consistent-delays-associated-wheel-spinning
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
---

# Little variation in the time between practice problems was weakly associated with unproductive persistence in online maths practice

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Among ASSISTments students who had worked 10 or more problems in a set, wheel-spinning was most common where the time between problems varied least, but this feature alone predicted it barely better than chance (cross-validated AUC 0.554). [→ Kai 2018](#kai-2018)

## Evidence

### Kai 2018

Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker (2018). Decision Tree Modeling of Wheel-Spinning and Productive Persistence in Skill Builders. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210

`q2 · i?` · `associational · r2`

Log data from 8,948 student-problem set pairs, 76.6% of them wheel-spinning (never mastering the set, or failing a later retention test). The feature is the standard deviation of the time between problems, so it measures evenness and not length: the report's own low-variation example includes a 12-day break. The average time between problems predicted about equally weakly (AUC 0.538). The authors suggest spacing practice may help, but say their findings are correlational and need randomised trials; teachers' choice of when to assign sets may also drive the timing.

> "The line graph in Figure 6 thus shows the proportion of students defined as wheel-spinning to be highest at very low standard deviation values of the length of time spent between encountering problems in a problem set. This implies that students who have consistent short delays between problems in a problem set are more likely to be wheel-spinning."

## Discussion


## Related Claims
- [Not requesting any hints in at least one problem is related to greater wheel-spinning, consistent with help avoidance](hint-avoidance-related-greater-wheel-spinning.md) — related
- [A decision tree built on tutoring log data distinguished unproductive from productive persistence in online maths practice only modestly better than chance](j48-model-distinguishes-wheel-spinning-productive-persistence.md) — related
- [Persistent students who asked for more than one answer-giving hint while leaving some problems without hints were more often stuck in unproductive persistence than persistent students overall](two-types-wheel-spinning-students-assistments.md) — related
- [Wheel-spinning detectors suffer a cold start problem, with almost all models below 20% precision and recall in the first three steps under the three correct in a row criterion](cold-start-first-three-steps.md) — related
