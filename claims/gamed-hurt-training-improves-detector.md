---
type: claim
title: Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort
description: Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort
id: gamed-hurt-training-improves-detector
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
evidence_strength: moderate
newest_evidence: 2004
recheck_by: 2007
sources:
  - id: baker-et-al-2004
    resource: "https://doi.org/10.1007/11527886_28"
    title: "Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll. (2004). Detecting When Students Game The System, Across Tutor Subjects and Classroom Cohorts. https://doi.org/10.1007/11527886_28"
    author: Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q3`
> **Currency** · newest study 2004 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2007**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` After adding two asymptotic-skill features, switching to correlation-based filtering, and training to detect only GAMED-HURT students, the model was significantly better than chance at distinguishing GAMED-HURT students from non-gaming students (A'=0.85, p<0.01) and from GAMED-NOT-HURT students (A'=0.96, p<0.01). [→ Baker et al. 2004](#baker-et-al-2004)

## Evidence

### Baker et al. 2004

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll. (2004). Detecting When Students Game The System, Across Tutor Subjects and Classroom Cohorts. https://doi.org/10.1007/11527886_28

`q3 · i?` · `design · r2`

Cross-validated detector performance within the original 2003 cohort and lesson. The article reports "A' =0.85, p< 0.01" against non-gaming students and "A' =0.96, p<0.01" against GAMED-NOT-HURT students.

> "our model was s ignificantly better than chance at distinguishing GAMED-HURT students from non-gami ng students (within the original classroom cohort and lesson), A' =0.85, p< 0.01, and at distinguishing GAMED-HURT students from GAMED-NOT-HURT students, A' =0.96, p<0.01."

## Discussion


## Related Claims
- [The 2004 cohort gamed 88% more frequently than the 2003 cohort, but a lower proportion of its gaming students had poor learning](cohort-gaming-frequency-difference.md) — related
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](gaming-detector-transfers-across-cohorts.md) — related
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](sensor-free-disengagement-detectors-accuracy.md) — related
- [The gaming detector does not transfer across tutor lessons without re-training](gaming-detector-fails-across-lessons.md) — related
- [GAMED-HURT students' predicted gaming concentrates on difficult skills while GAMED-NOT-HURT students' does not differ by difficulty](gamed-hurt-game-on-difficult-skills.md) — related
- [A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives](lrm-detects-gamed-hurt-students.md) — related
- [The same classifier is not significantly better than chance at detecting GAMED-NOT-HURT students](lrm-not-detect-gamed-not-hurt.md) — related
- [The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly](gaming-detector-training-set-accuracy.md) — related
