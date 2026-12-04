---
type: claim
title: Lesson-level (state) models predict gaming frequency substantially better than student-level (trait) models across 35 Cognitive Tutor lessons
description: Lesson-level (state) models predict gaming frequency substantially better than student-level (trait) models across 35 Cognitive Tutor lessons
id: state-explanations-predict-gaming-better-than-trait
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
evidence_strength: moderate
newest_evidence: 2006
sources:
  - id: baker-2006
    resource: "https://www.cs.cmu.edu/~rsbaker/B2007B.pdf"
    title: "Baker, R.S.J.d. (2006). Is Gaming the System State-or-Trait? Educational Data Mining Through the Multi-Contextual Application of a Validated Behavioral Model. Learning Sciences Research Institute, University of Nottingham. https://www.cs.cmu.edu/~rsbaker/B2007B.pdf"
    author: Baker, R.S.J.d
    q: 2
    i: "?"
    kind: associational
    rigour: 1
---

# Lesson-level (state) models predict gaming frequency substantially better than student-level (trait) models across 35 Cognitive Tutor lessons

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r1` · `q2`
> **Currency** · newest study 2006 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` A model assigning a term to each lesson achieves r2 of 0.55 with BiC of -2370, while a model assigning a term to each student achieves only r2 of 0.16 with BiC of 1382. [→ Baker 2006](#baker-2006)

## Evidence

### Baker 2006

Baker, R.S.J.d. (2006). Is Gaming the System State-or-Trait? Educational Data Mining Through the Multi-Contextual Application of a Validated Behavioral Model. Learning Sciences Research Institute, University of Nottingham. https://www.cs.cmu.edu/~rsbaker/B2007B.pdf

`q2 · i?` · `associational · r1`

Regression analysis of 3292 student/lesson gaming-frequency predictions from 240 students' Cognitive Tutor log data. The lesson model (35 parameters) reached "a considerably better r2 of 0.55"; the student model reached r2 of 0.16 with BiC 1382, indicating overfit.

> "The model achieves a considerably better r2 of 0.55, with a Bayesian Information Criterion (BiC) value of -2370. BiC values lower than zero mean that a model predicts the data better than could be expected by chance."

## Discussion


## Related Claims
- [The multi-context educational data mining method finds a much stronger state-behavior relationship (r2 = 0.55) than traditional questionnaire methods (r2 under 0.07)](multi-context-eddm-more-powerful-than-questionnaires.md) — related
- [The BiC difference between the state and trait models (3,752) constitutes very strong evidence favoring the state model](bic-difference-favors-state-model.md) — possibly the same claim (merge candidate)
- [Automated detectors of disengaged behaviors inferred from interaction-log data alone reached AUC over 0.8 for gaming and correlated 0.55 with observed off-task behavior](sensor-free-disengagement-detectors-accuracy.md) — related
- [In combined regressions, non-gaming steps predict better learning in each lesson while gaming steps directly predict learning only in the Percents lesson](non-gaming-steps-predict-posttest.md) — related
- [Gaming behavior is qualitatively similar across lessons, but lesson-specific top features correlate weakly with gaming in the other lesson](cross-lesson-feature-correlation-weak.md) — related
