---
type: claim
title: The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly
description: The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly
id: gaming-detector-training-set-accuracy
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
    kind: design
    rigour: 2
  - id: baker-et-al-2007-2
    resource: "https://doi.org/10.1007/s11257-007-9045-6"
    title: "Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6"
    author: Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Tested on its training set, the detector achieved A’ = 0.80 distinguishing students who gamed and had poorer learning from non-gaming students, statistically significantly better than chance (Z=5.00, two-tailed p<0.001). [→ Baker et al. 2007](#baker-et-al-2007)
`q2 i?` The detector is not simply catching students who learn poorly: it achieved only A’ = 0.53 at distinguishing students with poorer learning who do not game the system, not significantly different from chance. [→ Baker et al. 2007 (2)](#baker-et-al-2007-2)

## Evidence

### Baker et al. 2007

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `design · r2`

Evaluation on the training set of the Scatterplot lesson: the detector reached "an A’ value of 0.80" for GAMED-HURT versus non-gaming students, "statistically significantly better than chance, Z=5.00, two-tailed p<0.001".

> "the gaming detector achieved an A’ value of 0.80 at distinguishing students who gamed the system and had poorer learning, from non-gaming students. This result was statistically significantly better than chance, Z=5.00, two-tailed p<0.001."

### Baker et al. 2007 (2)

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `design · r2`

Control analysis on the same training set: against students with poorer learning who do not game, the detector achieved only "an A’ of 0.53", "not statistically significantly different than chance, Z=0.57, two-tailed p=0.57".

> "it only achieves an A’ of 0.53 at distinguishing students who have poorer learning but who do not game the system, a result which is not statistically significantly different than chance, Z=0.57, two-tailed p=0.57."

## Discussion


## Related Claims
- [The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation](gaming-detector-generalizes-new-students.md) — related
- [Gaming the system divides into two differentiable types of behavior, only one of which is associated with poorer learning](gaming-two-types-harmful-and-nonharmful.md) — related
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](gamed-hurt-training-improves-detector.md) — related
- [Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation](gaming-detector-transfers-across-lessons.md) — related
- [A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives](lrm-detects-gamed-hurt-students.md) — related
- [The same classifier is not significantly better than chance at detecting GAMED-NOT-HURT students](lrm-not-detect-gamed-not-hurt.md) — related
- [The gaming classifier is not simply identifying students with low post-test scores or low learning](gaming-detector-not-low-learning-classifier.md) — related
- [The gaming detector does not transfer across tutor lessons without re-training](gaming-detector-fails-across-lessons.md) — related
