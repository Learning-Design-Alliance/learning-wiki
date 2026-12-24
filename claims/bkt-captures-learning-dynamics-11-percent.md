---
type: claim
title: "Bayesian knowledge tracing captures temporal learning dynamics, achieving a mean 11% relative improvement in prediction over a stationary-response baseline across the five datasets"
description: "Bayesian knowledge tracing captures temporal learning dynamics, achieving a mean 11% relative improvement in prediction over a stationary-response baseline across the five datasets"
id: bkt-captures-learning-dynamics-11-percent
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: lindsey-et-al-2014
    resource: "https://proceedings.neurips.cc/paper_files/paper/2014/hash/a4bfca3e09377c477f2d70e104363061-Abstract.html"
    title: "Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://proceedings.neurips.cc/paper_files/paper/2014/hash/a4bfca3e09377c477f2d70e104363061-Abstract.html"
    author: Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Bayesian knowledge tracing captures temporal learning dynamics, achieving a mean 11% relative improvement in prediction over a stationary-response baseline across the five datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Using expert-provided skills, BKT achieved a mean 11% relative improvement over a baseline assuming a stationary probability of a correct response for each skill. [→ Lindsey et al. 2014](#lindsey-et-al-2014)

## Evidence

### Lindsey et al. 2014

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://proceedings.neurips.cc/paper_files/paper/2014/hash/a4bfca3e09377c477f2d70e104363061-Abstract.html

`q2 · i?` · `design · r2`

Model comparison on the five tutoring datasets (§4.3), run to verify the BKT learning assumption before the main evaluation: BKT with expert skills beat a stationary-probability baseline, with "a mean 11% relative improvement over the baseline model across the ﬁve datasets."

> "We compared BKT to a baseline model which assumes a stationary probability of a correct response for each skill. Using the expert-provided skills, BKT achieves a mean 11% relative improvement over the baseline model across the ﬁve datasets."

## Discussion


## Related Claims
- [Which knowledge-tracing model predicts learner performance best depends on the data, with logistic regression leading on smaller datasets and very long learner histories and deep knowledge tracing on large or sequential ones](knowledge-tracing-model-choice-depends-on-dataset.md) — related
- [Data-inferred skills (WCRP(β)) support better cross-validated performance prediction than expert-provided skills on three of five tutoring datasets and beat single-skill and exercise-specific baselines on all five](wcrp-outperforms-expert-skills-three-of-five.md) — related
- [Spectral Bayesian Knowledge Tracing, which reads students' answers in runs of three and allows four states of knowledge, predicted answers in one math tutor dataset with 92% accuracy against 86 to 87% for standard Bayesian Knowledge Tracing](spectral-bkt-beats-standard-bkt-accuracy-kdd2010.md) — related
