---
type: claim
title: The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation
description: The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation
id: gaming-detector-generalizes-new-students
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
    rigour: 3
---

# The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2`–`r3` · `q2`
> **Currency** · newest study 2007 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2010**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Under Leave-One-Out-Cross-Validation on the Scatterplot lesson, the detector achieved A’ = 0.73 distinguishing GAMED-HURT students from non-gaming students, significantly better than chance (Z=3.39, p<0.001). [→ Baker et al. 2007](#baker-et-al-2007)
`q2 i?` The drop in performance from training set to cross-validation, 0.80 to 0.73, was not statistically significant. [→ Baker et al. 2007 (2)](#baker-et-al-2007-2)

## Evidence

### Baker et al. 2007

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `design · r2`

Leave-One-Out-Cross-Validation on the Scatterplot lesson: the detector transferred to held-out students at "an A’ value of 0.73", "significantly better than chance, Z=3.39, p<0.001".

> "When the gaming detector’s generalizability was tested using Leave-One-Out-Cross-Validation, the detector achieved an A’ value of 0.73 at distinguishing students who gamed the system and had poorer learning, from non-gaming students. This result was significantly better than chance, Z=3.39, p<0.001."

### Baker et al. 2007 (2)

Ryan S.J.d. Baker, Albert T. Corbett, Ido Roll, Kenneth R. Koedinger. (2007). Developing a Generalizable Detector of When Students Game the System. https://doi.org/10.1007/s11257-007-9045-6

`q2 · i?` · `design · r3`

Same LOOCV analysis: the performance drop from training to cross-validation, "0.80 to 0.73", was "not statistically significant, Z=0.85, two-tailed p=0.39".

> "The drop in performance from the training set to cross-validation, 0.80 to 0.73, was not statistically significant, Z=0.85, two-tailed p=0.39."

## Discussion


## Related Claims
- [The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly](gaming-detector-training-set-accuracy.md) — related
- [A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives](lrm-detects-gamed-hurt-students.md) — related
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](gaming-detector-transfers-across-cohorts.md) — related
- [Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation](gaming-detector-transfers-across-lessons.md) — a broader claim this one bears on
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](sensor-free-disengagement-detectors-accuracy.md) — a broader claim this one bears on
