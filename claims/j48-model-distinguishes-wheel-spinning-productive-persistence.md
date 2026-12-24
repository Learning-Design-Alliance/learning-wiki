---
type: claim
title: "A decision tree built on tutoring log data distinguished unproductive from productive persistence in online maths practice only modestly better than chance"
description: "A decision tree built on tutoring log data distinguished unproductive from productive persistence in online maths practice only modestly better than chance"
id: j48-model-distinguishes-wheel-spinning-productive-persistence
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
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

# A decision tree built on tutoring log data distinguished unproductive from productive persistence in online maths practice only modestly better than chance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A 15-feature decision tree predicted whether ASSISTments students who had worked 10 or more problems in a set were wheel-spinning (never mastering it, or failing a later retention test) or persisting productively, with a cross-validated AUC of 0.684, falling to 0.636 when tested on students it had not seen; 0.5 is chance. [→ Kai 2018](#kai-2018)

## Evidence

### Kai 2018

Shimin Kai, Cristina Heffernan, Ma. Victoria Almeda, Neil Heffernan, Ryan S. Baker (2018). Decision Tree Modeling of Wheel-Spinning and Productive Persistence in Skill Builders. Journal of Educational Data Mining, Volume 10, No 1. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/210

`q2 · i?` · `associational · r2`

Log-data modeling of 8,948 persistent student-problem set pairs from ASSISTments Skill Builders (2014-2015 school year), validated with 10-fold cross-validation. The "AUC ROC value of 0.684" was achieved by a 15-feature J48 tree; the best single feature, variation in the time between problems, reached only 0.554, and a three-feature tree 0.628. Of the 8,948 pairs, 6,855 (76.6%) were wheel-spinning. The authors note that their way of selecting features tends to bias the estimates upwards.

> "The J48 model achieved an AUC ROC value of 0.684 under student-skill-level cross-validation. Under student-level cross-validation, AUC ROC decreased to 0.636."

## Discussion


## Related Claims
- [Persistent students who asked for more than one answer-giving hint while leaving some problems without hints were more often stuck in unproductive persistence than persistent students overall](two-types-wheel-spinning-students-assistments.md) — related
- [Little variation in the time between practice problems was weakly associated with unproductive persistence in online maths practice](short-consistent-delays-associated-wheel-spinning.md) — related
- [Not requesting any hints in at least one problem is related to greater wheel-spinning, consistent with help avoidance](hint-avoidance-related-greater-wheel-spinning.md) — related
- [BEAGLE's HIGH and LOW performer profiles differentiate by SRL strategy: HIGH performers allocate 72% of steps to PLANNING and MONITORING while LOW performers spend 50.8% trapped in ENACTING](beagle-profile-strategy-differentiation.md) — related
