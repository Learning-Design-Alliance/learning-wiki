---
type: claim
title: "Refining an expert's mapping of tutor questions to skills from student response data improved prediction of new students' answers in four of five maths tutoring datasets, by small margins"
description: "Refining an expert's mapping of tutor questions to skills from student response data improved prediction of new students' answers in four of five maths tutoring datasets, by small margins"
id: dafm-fine-tuned-improves-prediction-over-afm
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
sources:
  - id: pardos-2018
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/314"
    title: "Pardos, Z. A., & Dadu, A. (2018). dAFM: Fusing Psychometric and Connectionist Modeling for Q-matrix Refinement. Journal of Educational Data Mining, 10(2). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/314"
    author: "Pardos, Z. A., & Dadu, A."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Refining an expert's mapping of tutor questions to skills from student response data improved prediction of new students' answers in four of five maths tutoring datasets, by small margins

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Letting the expert's question-to-skill map (Q-matrix) adjust to the data after first fitting the Additive Factors Model (AFM) lowered test-set prediction error (RMSE) in four of five datasets, by 0.008 to 0.025; in Cognitive Tutor Bridge 2006-2007 it raised error from 0.350 to 0.357. It was the best model in eight of ten validation and test comparisons. [→ Pardos 2018](#pardos-2018)

## Evidence

### Pardos 2018

Pardos, Z. A., & Dadu, A. (2018). dAFM: Fusing Psychometric and Connectionist Modeling for Q-matrix Refinement. Journal of Educational Data Mining, 10(2). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/314

`q2 · i?` · `design · r2`

Comparison of six model variants on five ASSISTments and Cognitive Tutor datasets (59 to 28,436 students), with 20% of students held out for testing (Tables 7 and 8). The baseline keeps the expert map fixed. There is one split per dataset and no significance test or interval. The outcome is prediction of students' answers, not learning, and the authors say refinements should be validated by other means as well as predictive accuracy.

> "If the learned AFM model, including its Q-matrix, is ﬁne-tuned, the resultant model shows improvement in all datasets except for the CogTutor Bridge '06-'07 dataset and is the best model all-around in eight of the ten experiments (combining validation and test results)."

## Discussion


## Related Claims
- [Maths tutor skill maps that started from an expert's map and were refined with student data predicted answers better than maps learned from data alone in nearly all comparisons](expert-refined-qmatrix-beats-ground-up-learning.md) — related
- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
