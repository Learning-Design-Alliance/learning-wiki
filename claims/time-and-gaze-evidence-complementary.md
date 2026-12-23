---
type: claim
title: "Time and gaze-shift evidence are complementary predictors of self-explanation: time alone yields higher sensitivity, gaze shifts alone higher specificity, and the combination the best accuracy"
description: "Time and gaze-shift evidence are complementary predictors of self-explanation: time alone yields higher sensitivity, gaze shifts alone higher specificity, and the combination the best accuracy"
id: time-and-gaze-evidence-complementary
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-16
evidence_strength: moderate
newest_evidence: 2006
recheck_by: 2009
sources:
  - id: christina-merten-and-cristina-conati-2006
    resource: "https://doi.org/10.1145/1111449.1111465"
    title: "Christina Merten and Cristina Conati. (2006). Eye-Tracking to Model and Adapt to User Meta-cognition in Intelligent Learning Environments. https://www.cs.ubc.ca [doi:10.1145/1111449.1111465](https://doi.org/10.1145/1111449.1111465)"
    author: Christina Merten and Cristina Conati
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: christina-merten-and-cristina-conati-2006-2
    resource: "https://doi.org/10.1145/1111449.1111465"
    title: "Christina Merten and Cristina Conati. (2006). Eye-Tracking to Model and Adapt to User Meta-cognition in Intelligent Learning Environments. https://www.cs.ubc.ca [doi:10.1145/1111449.1111465](https://doi.org/10.1145/1111449.1111465)"
    author: Christina Merten and Cristina Conati
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Time and gaze-shift evidence are complementary predictors of self-explanation: time alone yields higher sensitivity, gaze shifts alone higher specificity, and the combination the best accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2006 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2009**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` For implicitSE assessment, time alone gave 67.9% sensitivity versus 62.3% for gaze shifts alone, while gaze shifts gave higher specificity (67.8% vs 64.8%); the combined predictor outperformed either on its own (73.0% combined). [→ Christina Merten and Cristina Conati 2006](#christina-merten-and-cristina-conati-2006)
`q2 i?` The same complementary pattern held for exploration assessment, with the combined predictor yielding the highest accuracy for each measure (75.1% combined). [→ Christina Merten and Cristina Conati 2006 (2)](#christina-merten-and-cristina-conati-2006-2)

## Evidence

### Christina Merten and Cristina Conati 2006

Christina Merten and Cristina Conati. (2006). Eye-Tracking to Model and Adapt to User Meta-cognition in Intelligent Learning Environments. https://www.cs.ubc.ca [doi:10.1145/1111449.1111465](https://doi.org/10.1145/1111449.1111465)

`q2 · i?` · `design · r2`

Model 3 log files from the new study were rerun twice, once withholding eye-tracking data and once withholding time data (Table 7). The authors note these findings match the original user study and are consistent with time overestimating self-explanation.

> "information on time alone generates higher sensitivity than information on gaze shifts alone, while the latter generates higher specificity"

### Christina Merten and Cristina Conati 2006 (2)

Christina Merten and Cristina Conati. (2006). Eye-Tracking to Model and Adapt to User Meta-cognition in Intelligent Learning Environments. https://www.cs.ubc.ca [doi:10.1145/1111449.1111465](https://doi.org/10.1145/1111449.1111465)

`q2 · i?` · `design · r2`

Similar evidence-withholding analysis for exploration nodes (Table 8): time-only combined accuracy 72.1%, gaze-only 71.6%, both 75.1%. Each single predictor "seems to succeed where the other fails", which the authors link to the combined predictor's high accuracy.

> "It should also be noted that each si ngle predictor seems to succeed where the other fails so this comp limentary behavior likely contributes to the high accuracy of the combined predictor."

## Discussion


## Related Claims

- [Adding eye-tracking evidence to ACE's student model significantly improves assessment of implicit self-explanation over a time-only model](eye-tracking-improves-implicit-se-assessment.md)
- [More accurate assessment of self-explanation significantly improves the model's assessment of student learning through exploration](se-assessment-improves-exploration-assessment.md)
- [Leave-one-out cross-validation over 36 students confirms significant accuracy and stability gains from eye-tracking in both self-explanation and exploration assessment](cross-validation-confirms-eye-tracking-gains.md) — related
- [In an initial eye-tracking study, time on action predicted self-explanation (16-second threshold) and gaze shifts were most reliable at detecting its absence](initial-study-time-and-gaze-predict-self-explanation.md) — related
- [Eye-tracker attention patterns significantly improved a student model's ability to capture self-explanation versus a time-based predictor](eye-tracking-improves-self-explanation-modeling.md) — a broader claim this one bears on
