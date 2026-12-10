---
type: claim
title: A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives
description: A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives
id: lrm-detects-gamed-hurt-students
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
  - id: baker-et-al-2004-2
    resource: "https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    title: "Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems"
    author: Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger
    q: 2
    i: "?"
    kind: associational
    rigour: 1
---

# A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r1` · `q2`
> **Currency** · newest study 2004 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2007**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A model trained to treat both gaming groups as gaming is significantly better than chance at classifying GAMED-HURT students as gaming (A' =0.82, p<0.001). [→ Baker et al. 2004](#baker-et-al-2004)
`q2 i?` At the threshold with the highest hits-to-false-positives ratio, the classifier correctly identifies 88% of GAMED-HURT students while classifying only 15% of non-gaming students as gaming. [→ Baker et al. 2004 (2)](#baker-et-al-2004-2)

## Evidence

### Baker et al. 2004

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems

`q2 · i?` · `design · r2`

Leave-one-out cross-validated evaluation of the Latent Response Model classifier, trained on log features, observations, and outcomes from 70 students: it was "significantly better than chance at classifying the GAMED-HURT students as gaming (A' =0.82, p<0.001)".

> "If we take a model trained to treat both GAMED-HURT and GAMED-NOT-HURT students as gaming, it is significantly better than chance at classifying the GAMED-HURT students as gaming (A' =0.82, p<0.001)."

### Baker et al. 2004 (2)

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems

`q2 · i?` · `associational · r1`

Operating-point analysis of the cross-validated classifier, whose hits/false-positive tradeoff is shown in the ROC curve in Figure 1: it "correctly identifies 88% of the GAMED-HURT students as gaming, while only classifying 15% of the non-gaming students as gaming".

> "At the threshold value with the highest ratio between hits and false positives, this classifier correctly identifies 88% of the GAMED-HURT students as gaming, while only classifying 15% of the non-gaming students as gaming."

## Discussion


## Related Claims
- [The gaming classifier is not simply identifying students with low post-test scores or low learning](gaming-detector-not-low-learning-classifier.md) — related
- [The same classifier is not significantly better than chance at detecting GAMED-NOT-HURT students](lrm-not-detect-gamed-not-hurt.md) — related
- [A machine-learned gaming detector transfers across student cohorts, performing significantly better than chance when applied as-is to a new cohort](gaming-detector-transfers-across-cohorts.md) — related
- [Training the detector to target only GAMED-HURT students and adding asymptotic-skill features significantly improved detection within the original cohort](gamed-hurt-training-improves-detector.md) — related
- [The gaming detector does not transfer across tutor lessons without re-training](gaming-detector-fails-across-lessons.md) — related
- [The gaming detector generalizes to new students, achieving A’ = 0.73 under leave-one-out cross-validation](gaming-detector-generalizes-new-students.md) — related
- [The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly](gaming-detector-training-set-accuracy.md) — related
