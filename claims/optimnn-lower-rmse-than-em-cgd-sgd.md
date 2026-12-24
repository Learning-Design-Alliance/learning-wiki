---
type: claim
title: "Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent"
description: "Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent"
id: optimnn-lower-rmse-than-em-cgd-sgd
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-26
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: badrinath-2023
    resource: "https://eric.ed.gov/?id=EJ1458433"
    title: "Badrinath, A., & Pardos, Z. (2023). Optimizing Bayesian Knowledge Tracing with Neural Network Parameter Generation. https://eric.ed.gov/?id=EJ1458433"
    author: "Badrinath, A., & Pardos, Z."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Fitting Bayesian Knowledge Tracing with a parameter-generating neural network predicted students' answers slightly better on average than fitting it by expectation maximization or gradient descent

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On held-out data from four tutoring datasets, OptimNN's RMSE averaged 4.0% lower than expectation maximization's, 24.2% lower than conjugate gradient descent's and 1.8% lower than stochastic gradient descent's, but it was not lower in every comparison. [→ Badrinath 2023](#badrinath-2023)

## Evidence

### Badrinath 2023

Badrinath, A., & Pardos, Z. (2023). Optimizing Bayesian Knowledge Tracing with Neural Network Parameter Generation. https://eric.ed.gov/?id=EJ1458433

`q2 · i? · the article prints no standardised effect size for this finding` · `design · r2`

Test RMSE (Table 2) on two ASSISTments and two Cognitive Tutor datasets for standard BKT and two item-level variants (KT-IDEM and ILE), fitted by OptimNN, expectation maximization (EM), conjugate gradient descent (CGD) or stochastic gradient descent (SGD). For standard BKT the gain over EM was from 0.395 to 0.372 on ASSISTments 2009-10, nil on Algebra 2008-09 (0.332 for both) and 0.002 to 0.003 on the other two. The paper calls OptimNN comparable to SGD on ASSISTments 2009-10, where SGD was lower for ILE (0.376 against 0.385), and significantly better than SGD on the other three. CGD was run on standard BKT only, and EM on the item-level variants only for ASSISTments 2009-10. The outcome is accuracy in predicting answers, not student learning.

> "To fit BKT parameters on these datasets, OptimNN shows decreased RMSE compared to all prior methods, with an average improvement of 4.0% over EM, 24.2% over CGD and 1.8% over SGD (where results are available for each method)."

## Discussion


## Related Claims
- [On the ASSISTments 2020 dataset, StanBKT inference methods achieve nearly identical predictive performance while differing mainly in fit time](stanbkt-methods-comparable-predictive-performance-assistments-2020.md) — related
- [Bayesian knowledge tracing predicted Grade 5 students' first attempts at steps in a weather science game with 77% accuracy](bkt-fits-raging-skies-process-data.md) — related
- [A transformer that generates Bayesian Knowledge Tracing parameters predicted students' answers about as well as deep knowledge-tracing models and better than standard BKT on four tutoring datasets](bktransformer-rivals-deep-kt-auc.md) — related
- [Spectral Bayesian Knowledge Tracing predicted students' answers no better than standard Bayesian Knowledge Tracing at their first practice of a skill, but 5 to 8 percentage points more accurately from the second practice on, in one math tutor dataset](spectral-bkt-advantage-varies-by-opportunity.md) — related
- [Spectral Bayesian Knowledge Tracing, which reads students' answers in runs of three and allows four states of knowledge, predicted answers in one math tutor dataset with 92% accuracy against 86 to 87% for standard Bayesian Knowledge Tracing](spectral-bkt-beats-standard-bkt-accuracy-kdd2010.md) — related
