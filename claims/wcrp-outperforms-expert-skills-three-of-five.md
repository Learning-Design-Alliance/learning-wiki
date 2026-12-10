---
type: claim
title: Data-inferred skills (WCRP(β)) support better cross-validated performance prediction than expert-provided skills on three of five tutoring datasets and beat single-skill and exercise-specific baselines on all five
description: Data-inferred skills (WCRP(β)) support better cross-validated performance prediction than expert-provided skills on three of five tutoring datasets and beat single-skill and exercise-specific baselines on all five
id: wcrp-outperforms-expert-skills-three-of-five
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: lindsey-et-al-2014
    resource: "https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    title: "Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    author: Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: lindsey-et-al-2014-2
    resource: "https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    title: "Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    author: Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Data-inferred skills (WCRP(β)) support better cross-validated performance prediction than expert-provided skills on three of five tutoring datasets and beat single-skill and exercise-specific baselines on all five

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across five tutoring datasets, skills assigned by the inferred-bias WCRP were consistently better than the single-skill and exercise-specific baselines in cross-validated AUC. [→ Lindsey et al. 2014](#lindsey-et-al-2014)
`q2 i?` WCRP(β) outperformed the expert-provided skills, doing significantly better on three datasets and equivalently on two. [→ Lindsey et al. 2014 (2)](#lindsey-et-al-2014-2)

## Evidence

### Lindsey et al. 2014

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q2 · i?` · `design · r2`

Cross-validated prediction evaluation (§4.3) on five tutoring datasets: ten replications of five-fold cross validation comparing skill-assignment methods under BKT, scored by mean AUC. The inferred-skill model was "consistently better than both the single and exercise-speciﬁc baselines across all ﬁve datasets."

> "WCRP(β) is consistently better than both the single and exercise-speciﬁc baselines across all ﬁve datasets."

### Lindsey et al. 2014 (2)

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q2 · i?` · `design · r2`

Same cross-validated AUC evaluation (§4.3): the data-inferred assignment "outperforms expert by doing signiﬁcantly better on three datasets and equivalently on two." No standardized effect size is printed; the reported metric is mean AUC.

> "WCRP(β) also outperforms expert by doing signiﬁcantly better on three datasets and equivalently on two."

## Discussion


## Related Claims
- [Expert Labels Little Prediction Value](expert-labels-little-prediction-value.md)
- [In WCRP sampling, increasing expert-labeling bias improves recovery of expert skills independent of α′, and α′ affects the number of induced skills only when bias is weak](wcrp-bias-and-concentration-effects.md) — related
- [Bayesian knowledge tracing captures temporal learning dynamics, achieving a mean 11% relative improvement in prediction over a stationary-response baseline across the five datasets](bkt-captures-learning-dynamics-11-percent.md) — related
