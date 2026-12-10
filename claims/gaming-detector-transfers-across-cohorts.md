---
type: claim
title: A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort
description: A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort
id: gaming-detector-transfers-across-cohorts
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
    kind: associational
    rigour: 2
---

# A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2004 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2007**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Models trained on either the 2003 or 2004 cohort transferred as-is to the other cohort and performed significantly better than chance at detecting GAMED-HURT students, though in 3 of 4 comparisons they were significantly better within their training cohort. [→ Baker et al. 2004](#baker-et-al-2004)

## Evidence

### Baker et al. 2004

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll. (2004). Detecting When Students Game The System, Across Tutor Subjects and Classroom Cohorts. https://doi.org/10.1007/11527886_28

`q3 · i?` · `associational · r2`

Cross-validation analysis of detector transfer between the 2003 and 2004 cohorts (Table 1), reported as A' values. The article states models "could be transferred as-is to the other cohort, without any re-fitting" and performed significantly better than chance, but were significantly better within the training population in 3 of 4 comparisons.

> "a model trained on either cohort could be transferred as-is to the other cohort, without any re-fitting, and perform s ignificantly better than chance at detecting GAMED-HURT students"

## Discussion


## Related Claims
- [The 2004 cohort gamed 88% more frequently than the 2003 cohort, but a lower proportion of its gaming students had poor learning](cohort-gaming-frequency-difference.md) — related
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](gamed-hurt-training-improves-detector.md) — related
- [The gaming detector does not transfer across tutor lessons without re-training](gaming-detector-fails-across-lessons.md) — related
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](sensor-free-disengagement-detectors-accuracy.md) — a broader claim this one bears on
- [A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives](lrm-detects-gamed-hurt-students.md) — related
- [The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation](gaming-detector-generalizes-new-students.md) — related
- [Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation](gaming-detector-transfers-across-lessons.md) — related
