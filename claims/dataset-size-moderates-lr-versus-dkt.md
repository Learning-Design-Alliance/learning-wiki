---
type: claim
title: "Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more"
description: "Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more"
id: dataset-size-moderates-lr-versus-dkt
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: theophile-gervet-2020
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: theophile-gervet-2020-2
    resource: "https://doi.org/10.5281/zenodo.4143614"
    title: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)"
    author: "Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the Squirrel AI mathematics dataset, the best logistic regression model (Best-LR) had the higher AUC when trained on fewer than one million interactions, and Deep Knowledge Tracing (DKT) had the higher AUC above that. [→ Theophile Gervet 2020](#theophile-gervet-2020)
`q2 i?` The authors argue that the number of students per question and per skill describes a dataset's useful size better than its total number of interactions. [→ Theophile Gervet 2020 (2)](#theophile-gervet-2020-2)

## Evidence

### Theophile Gervet 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Experiment on one dataset (24,500 middle-school students, 6,003,641 interactions) that trained both models on growing samples of the data across 5 folds (Figure 5). On the full data the gap was small (AUC 0.772 for DKT, 0.765 for Best-LR). Across the nine datasets, logistic regression also led on the three with the fewest students per question.

> "Best-LR dominates in the low and medium data regimes (fewer than one million interactions), and DKT takes over in the high data regime."

### Theophile Gervet 2020 (2)

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Authors' interpretation of the cross-dataset pattern: the engineering statics dataset has the fewest interactions (189,297) yet DKT does well on it, which they put down to its having enough students per question and skill, unlike the much larger Bridge to Algebra dataset. This was not tested separately.

> "for generalization purposes, the number of learners per item and per KC of a dataset better capture its size than the number of interactions it contains"

## Discussion


## Related Claims
- [Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five](best-lr-and-dkt-lead-markov-methods-lag-nine-datasets.md) — related
- [Deep Knowledge Tracing predicted a new student's answers near its best after 10 answers where logistic regression needed 60, but stopped improving after about 1,000](dkt-long-term-information-and-faster-burn-in.md) — related
- [Deep Knowledge Tracing limited to one skill at a time still predicted answers better than logistic regression on two datasets where students work mostly in sequence, but not on two others](dkt-better-exploits-temporal-order.md) — related
- [Deep Knowledge Tracing predicted students' answers best on most datasets when fed the skill practised and asked to predict the individual question](dkt-input-output-representation-affects-performance.md) — related
- [No single learner model was best across the six datasets, justifying a broad multi-model approach](no-single-learner-model-best-across-datasets.md) — related
- [Self-attentive knowledge tracing predicted students' answers no better than Deep Knowledge Tracing on any of nine tutoring datasets, contrary to an earlier report of large gains](sakt-underperforms-dkt-all-datasets.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — a broader claim this one bears on
- [Tagging questions with expert-defined skills improved a logistic model's prediction of students' answers by about 0.01 AUC or less on seven of nine tutoring datasets](expert-kc-models-add-little-to-performance-prediction.md) — related
