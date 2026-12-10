---
type: claim
title: The gaming detector does not transfer across tutor lessons without re-training
description: The gaming detector does not transfer across tutor lessons without re-training
id: gaming-detector-fails-across-lessons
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

# The gaming detector does not transfer across tutor lessons without re-training

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q3`
> **Currency** · newest study 2004 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2007**: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Though both lesson-specific models were significantly better than chance within their training lesson, neither was significantly better than chance when transferred to the other lesson (scatterplot vs. geometry). [→ Baker et al. 2004](#baker-et-al-2004)

## Evidence

### Baker et al. 2004

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger, Ido Roll. (2004). Detecting When Students Game The System, Across Tutor Subjects and Classroom Cohorts. https://doi.org/10.1007/11527886_28

`q3 · i?` · `associational · r2`

Transfer analysis between the scatterplot and geometry tutor lessons (Table 2), reported as A' values. The article reports that "neither model wa s significantly better than chance when transferred to the other lesson," despite within-lesson success.

> "Though both models  were significantly better than chance within the training lesson, neither model wa s significantly better than chance when transferred to the other lesson."

## Discussion


## Related Claims
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](gamed-hurt-training-improves-detector.md) — related
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](gaming-detector-transfers-across-cohorts.md) — related
- [Gaming behavior is qualitatively similar across lessons, but lesson-specific top features correlate weakly with gaming in the other lesson](cross-lesson-feature-correlation-weak.md) — related
- [The gaming detector transfers to tutor lessons it was not trained on with only mild, non-statistically significant degradation](detector-transfers-to-untrained-lessons.md) — reports the opposite
- [A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives](lrm-detects-gamed-hurt-students.md) — related
- [The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly](gaming-detector-training-set-accuracy.md) — related
- [Detectors trained on three Cognitive Tutor lessons transfer to a left-out fourth lesson with no statistically significant degradation](gaming-detector-transfers-across-lessons.md) — reports the opposite
