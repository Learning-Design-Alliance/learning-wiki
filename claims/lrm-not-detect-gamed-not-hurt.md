---
type: claim
title: The same classifier is not significantly better than chance at detecting GAMED-NOT-HURT students
description: The same classifier is not significantly better than chance at detecting GAMED-NOT-HURT students
id: lrm-not-detect-gamed-not-hurt
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2004
recheck_by: 2007
sources:
  - id: baker-et-al-2004
    resource: "https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    title: "Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    author: Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The same classifier is not significantly better than chance at detecting GAMED-NOT-HURT students

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2004 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2007**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The model trained on both gaming groups does not classify GAMED-NOT-HURT students as gaming significantly better than chance (A' =0.57, p=0.58). [→ Baker et al. 2004](#baker-et-al-2004)

## Evidence

### Baker et al. 2004

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems

`q2 · i?` · `design · r2`

Cross-validated evaluation of the same classifier on students observed gaming without apparent learning harm: it was "not significantly better than chance at classifying the GAMED-NOT-HURT students as gaming (A' =0.57, p=0.58)"; equivalence was not tested.

> "the same model is not significantly better than chance at classifying the GAMED-NOT-HURT students as gaming (A' =0.57, p=0.58)."

## Discussion


## Related Claims
- [The gaming classifier is not simply identifying students with low post-test scores or low learning](gaming-detector-not-low-learning-classifier.md) — related
- [A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives](lrm-detects-gamed-hurt-students.md) — related
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](gamed-hurt-training-improves-detector.md) — related
- [The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly](gaming-detector-training-set-accuracy.md) — related
