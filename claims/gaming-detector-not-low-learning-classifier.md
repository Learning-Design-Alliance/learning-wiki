---
type: claim
title: The gaming classifier is not simply identifying students with low post-test scores or low learning
description: The gaming classifier is not simply identifying students with low post-test scores or low learning
id: gaming-detector-not-low-learning-classifier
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
    kind: associational
    rigour: 2
---

# The gaming classifier is not simply identifying students with low post-test scores or low learning

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2004 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2007**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The model is not better than chance at classifying students with low post-test scores (A' =0.60, p=0.35) or students with low learning (A' =0.56, p=0.59). [→ Baker et al. 2004](#baker-et-al-2004)

## Evidence

### Baker et al. 2004

Ryan Shaun Baker, Albert T. Corbett, Kenneth R. Koedinger. (2004). Detecting Student Misuse of Intelligent Tutoring Systems. https://scholar.google.com/scholar?q=Detecting+Student+Misuse+of+Intelligent+Tutoring+Systems

`q2 · i?` · `associational · r2`

Discriminant-validity check of the cross-validated classifier: it was "not better than chance at classifying students with low post-test scores (A' =0.60, p=0.35)" or students with low learning (A' =0.56, p=0.59), despite gaming being negatively correlated with post-test score.

> "Our model is not better than chance at classifying students with low post-test scores (A' =0.60, p=0.35) or students with low learning (low pre-test and low post-test) (A' =0.56, p=0.59)."

## Discussion


## Related Claims
- [A cross-validated machine-learned classifier significantly better than chance detects GAMED-HURT students, with high hits and low false positives](lrm-detects-gamed-hurt-students.md) — related
- [The same classifier is not significantly better than chance at detecting GAMED-NOT-HURT students](lrm-not-detect-gamed-not-hurt.md) — related
- [The gaming detector distinguishes GAMED-HURT from non-gaming students at A’ = 0.80 on its training set and does not simply detect students who learn poorly](gaming-detector-training-set-accuracy.md) — related
