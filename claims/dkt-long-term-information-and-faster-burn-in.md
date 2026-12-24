---
type: claim
title: "Deep Knowledge Tracing predicted a new student's answers near its best after 10 answers where logistic regression needed 60, but stopped improving after about 1,000"
description: "Deep Knowledge Tracing predicted a new student's answers near its best after 10 answers where logistic regression needed 60, but stopped improving after about 1,000"
id: dkt-long-term-information-and-faster-burn-in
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
    kind: associational
    rigour: 2
---

# Deep Knowledge Tracing predicted a new student's answers near its best after 10 answers where logistic regression needed 60, but stopped improving after about 1,000

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On a Spanish-practice dataset, Deep Knowledge Tracing (DKT) stopped improving after about 1,000 answers per student while the best logistic regression model (Best-LR) kept improving, which the authors read as DKT losing long-term information. [→ Theophile Gervet 2020](#theophile-gervet-2020)
`q2 i?` On the Squirrel AI mathematics dataset, DKT needed about 10 answers from a new student to come close to its best accuracy, against 60 for Best-LR. [→ Theophile Gervet 2020 (2)](#theophile-gervet-2020-2)

## Evidence

### Theophile Gervet 2020

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

AUC plotted against the number of answers available per student on the Spanish dataset (182 middle-school students, median 2,924 answers each; Figure 6), with a similar pattern on Bridge to Algebra. The authors attribute it to a known weakness of recurrent networks and note that thousands of answers per student is unusual in tutoring systems.

> "DKT plateaus after 1000 student interactions, whereas Best-LR keeps improving with more data."

### Theophile Gervet 2020 (2)

Gervet, T., Koedinger, K., Schneider, J., & Mitchell, T. (2020). When is Deep Learning the Best Approach to Knowledge Tracing? Journal of Educational Data Mining, 12(3). https://eric.ed.gov/?id=EJ1273917. [doi:10.5281/zenodo.4143614](https://doi.org/10.5281/zenodo.4143614)

`q2 · i? · the article prints no effect size for this finding` · `associational · r2`

AUC plotted against the number of answers available on a new student in the Squirrel dataset (24,500 students; Figure 7). The authors saw a similar pattern to varying degrees on most datasets and could not explain it.

> "In only 10 interactions, DKT reaches close to peak performance, whereas Best-LR needs 60."

## Discussion


## Related Claims
- [Logistic regression predicted students' answers better than Deep Knowledge Tracing with fewer than one million training interactions from a mathematics tutor, and worse with more](dataset-size-moderates-lr-versus-dkt.md) — related
- [Deep Knowledge Tracing limited to one skill at a time still predicted answers better than logistic regression on two datasets where students work mostly in sequence, but not on two others](dkt-better-exploits-temporal-order.md) — related
- [Logistic regression with well-chosen features predicted students' next answers best on four of nine tutoring datasets, and Deep Knowledge Tracing did on the other five](best-lr-and-dkt-lead-markov-methods-lag-nine-datasets.md) — related
- [Current best learner performance models are severely biased outside the interval containing most of the data, hindering downstream adaptive policies and open learner models](learner-models-miscalibrated-outside-data-interval.md) — related
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — a broader claim this one bears on
- [Counting a student's total past correct answers and attempts improved prediction of the next answer, while counts by recent time window helped a neural network on two datasets but not logistic regression](time-window-features-null-for-lr-boost-nonlinear.md) — related
