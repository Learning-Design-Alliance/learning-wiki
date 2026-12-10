---
type: claim
title: Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation
description: Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation
id: gaming-detector-transfers-across-lessons
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2007
recheck_by: 2010
sources:
  - id: baker-et-al-2007
    resource: "https://doi.org/10.1007/s11257-007-9045-6"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: associational
    rigour: 2
  - id: baker-et-al-2007-2
    resource: "https://doi.org/10.1007/s11257-007-9045-6"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Detectors trained on three lessons averaged A’ = 0.85 at distinguishing GAMED-HURT students from non-gamers in training lessons and A’ = 0.80 in test lessons, a difference that was not statistically significant. [→ Baker et al. 2007](#baker-et-al-2007)
`q2 i?` The same detectors averaged A’ = 0.86 at distinguishing GAMED-HURT from GAMED-NOT-HURT students in training lessons and A’ = 0.80 in test lessons, a difference that was not significant. [→ Baker et al. 2007 (2)](#baker-et-al-2007-2)

## Evidence

### Baker et al. 2007

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `associational · r2`

Cross-lesson transfer evaluation, training on three lessons and testing on the left-out fourth across all splits: average "A’ of 0.85" in training lessons versus "A’ of 0.80" in test lessons for GAMED-HURT versus non-gamers.

> "The gaming detectors trained on three lessons achieve an average A’ of 0.85 at distinguishing GAMED-HURT students from non-gamers, in the training lessons, and an average A’ of 0.80 at making the same distinction in the test lessons"

### Baker et al. 2007 (2)

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `associational · r2`

Same transfer evaluation for the two gaming types: "an average A’ of 0.86" in training lessons versus "an average A’ of 0.80" in test lessons, as shown in Table 3.

> "These detectors achieve an average A’ of 0.86 at distinguishing GAMED-HURT students from GAMED-NOT-HURT students, in the training lessons, and an average A’ of 0.80 at making the same distinction in the test lessons, as shown in Table 3."

## Discussion


## Related Claims
- [The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation](gaming-detector-generalizes-new-students.md) — a narrower finding that bears on this claim
- [The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly](gaming-detector-training-set-accuracy.md) — related
- [The gaming detector transfers to tutor lessons it was not trained on with only mild, non-statistically significant degradation](detector-transfers-to-untrained-lessons.md) — possibly the same claim (merge candidate)
- [The gaming detector does not transfer across tutor lessons without re-training](gaming-detector-fails-across-lessons.md) — reports the opposite
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](gaming-detector-transfers-across-cohorts.md) — related
