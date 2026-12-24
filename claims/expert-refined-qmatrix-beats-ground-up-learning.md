---
type: claim
title: "Maths tutor skill maps that started from an expert's map and were refined with student data predicted answers better than maps learned from data alone in nearly all comparisons"
description: "Maths tutor skill maps that started from an expert's map and were refined with student data predicted answers better than maps learned from data alone in nearly all comparisons"
id: expert-refined-qmatrix-beats-ground-up-learning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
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

# Maths tutor skill maps that started from an expert's map and were refined with student data predicted answers better than maps learned from data alone in nearly all comparisons

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A question-to-skill map (Q-matrix) started from the expert's version and refined with student data had lower prediction error than one learned from a random start in nine of ten validation and test comparisons, and the two-stage fine-tuned version did in all ten. The expert's map left unrefined beat the learned one only in the two Cognitive Tutor Bridge datasets and did worse in the other three. [→ Pardos 2018](#pardos-2018)

## Evidence

### Pardos 2018

Pardos, Z. A., & Dadu, A. (2018). dAFM: Fusing Psychometric and Connectionist Modeling for Q-matrix Refinement. Journal of Educational Data Mining, 10(2). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/314

`q2 · i?` · `design · r2`

Prediction error (RMSE) on held-out students in five ASSISTments and Cognitive Tutor datasets (Tables 7 and 8). Test-set error for the refined expert map against the map learned from data was 0.359 against 0.395 in Bridge 2006-2007 and 0.282 against 0.291 in ASSISTments 2012-2013. The text places the one exception in the Geometry validation set, but the tables show it in the Geometry test set (0.4207 against 0.4191), a dataset of only 59 students. There is one split per dataset and no significance test, and the outcome is prediction, not learning.

> "Comparing a random to an expert initialized Q-matrix, the expert reﬁned model outperforms the KC model learned from the ground-up in all cases except for on the validation set of Geometry."

## Discussion


## Related Claims
- [Refining an expert's mapping of tutor questions to skills from student response data improved prediction of new students' answers in four of five maths tutoring datasets, by small margins](dafm-fine-tuned-improves-prediction-over-afm.md) — related
- [LFA-discovered cognitive models outperformed both original in-use and best hand-generated models in all eleven DataShop datasets](lfa-discovered-models-beat-hand-generated-eleven-datasets.md) — related
- [Refining the Q-matrix with exercise text improves prediction performance of NeuralCDM+ over NeuralCDM](qmatrix-text-refining-improves-prediction.md) — a narrower finding that bears on this claim
