---
type: claim
title: "Adding students' hint-taking to a knowledge-tracing model raised its accuracy in predicting correct answers by only about 0.2 AUC percentage points in two tutoring datasets"
description: "Adding students' hint-taking to a knowledge-tracing model raised its accuracy in predicting correct answers by only about 0.2 AUC percentage points in two tutoring datasets"
id: auxiliary-hint-task-improves-knowledge-tracing
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
sources:
  - id: ritwick-chaudhry-2017
    resource: "https://eric.ed.gov/?id=ED593119"
    title: "Chaudhry, R., Singh, H., Dogga, P., & Saini, S. K. (2018). Modeling Hint-Taking Behavior and Knowledge State of Students with Multi-Task Learning. Proceedings of the 11th International Conference on Educational Data Mining. https://eric.ed.gov/?id=ED593119"
    author: "Chaudhry, R., Singh, H., Dogga, P., & Saini, S. K."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Adding students' hint-taking to a knowledge-tracing model raised its accuracy in predicting correct answers by only about 0.2 AUC percentage points in two tutoring datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Colearn, a model that takes past hints as input and predicts hint-taking as well as correctness, reached a knowledge-tracing AUC 0.25 percentage points higher on ASSISTments and 0.18 points higher on Junyi than DKVMN, the same kind of model without hints. [→ Ritwick Chaudhry 2017](#ritwick-chaudhry-2017)

## Evidence

### Ritwick Chaudhry 2017

Chaudhry, R., Singh, H., Dogga, P., & Saini, S. K. (2018). Modeling Hint-Taking Behavior and Knowledge State of Students with Multi-Task Learning. Proceedings of the 11th International Conference on Educational Data Mining. https://eric.ed.gov/?id=ED593119

`q2 · i?` · `design · r2`

Knowledge tracing results (Table 4: Colearn 81.48±0.04% vs DKVMN 81.23±0.02% on ASSISTments; 80.56±0.009% vs 80.38±0.007% on Junyi). The baseline, DKVMN, is another memory-augmented deep learning model that counts a hint as a wrong answer. The logs cover 4,151 students (ASSISTments) and 199,549 students (Junyi); 20% of students were held out for testing, and values are means and standard deviations over five random starts, with no significance test. Joint training also raised the AUC for predicting hint-taking itself by a small margin (91.12% to 91.75% on ASSISTments, 92.31% to 92.34% on Junyi). The authors conclude that past hint-taking tells little about whether the next answer will be correct, and that the practical gain is running one model instead of two. The Junyi log does not say whether a hint came before or after an attempt.

> "Additionally, Colearn improves the performance on the knowledge tracing task for ASSISTment dataset by 0.25% point and for Junyi dataset by 0.18% points."

## Discussion


## Related Claims
- [A deep learning model using a student's whole response history predicted hint-taking 12 to 15 AUC percentage points better than one using only the last four actions](memory-augmented-model-improves-hint-prediction.md) — related
- [Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression](time-window-features-null-for-lr-boost-nonlinear.md) — related
