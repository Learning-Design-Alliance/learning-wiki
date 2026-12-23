---
type: claim
title: Evolved multi-gene GP solutions exhibit an accuracy-complexity trade-off with a non-dominated Pareto front
description: Evolved multi-gene GP solutions exhibit an accuracy-complexity trade-off with a non-dominated Pareto front
id: mggp-pareto-accuracy-complexity-tradeoff
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-17
evidence_strength: weak
newest_evidence: 2015
sources:
  - id: jo-orove-2015
    resource: "https://doi.org/10.48550/arXiv.1503.03211"
    title: "J.O. Orove, N.E. Osegi, B.O. Eke. (2015). A Multi-Gene Genetic Programming Application for Predicting Students Failure at School. Originally published 2013. [doi:10.48550/arXiv.1503.03211](https://doi.org/10.48550/arXiv.1503.03211)"
    author: J.O. Orove, N.E. Osegi, B.O. Eke
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Evolved multi-gene GP solutions exhibit an accuracy-complexity trade-off with a non-dominated Pareto front

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2015 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` The final GP population shows a trade-off between fit accuracy and model complexity, with Pareto-front solutions non-dominated in both respects. [→ J.O. Orove 2015](#jo-orove-2015)

## Evidence

### J.O. Orove 2015

J.O. Orove, N.E. Osegi, B.O. Eke. (2015). A Multi-Gene Genetic Programming Application for Predicting Students Failure at School. Originally published 2013. [doi:10.48550/arXiv.1503.03211](https://doi.org/10.48550/arXiv.1503.03211)

`q1 · i?` · `design · r2`

Numerical result shown in Figure 6 (fitness vs. complexity of the evolved multi-gene GP solutions), with blue points as dominated solutions and green points as the Pareto front. The article notes that a lower fitness value implies higher model complexity and vice-versa.

> "Solutions which are on the Pareto front are non -dominated in the sense that there are no solutions which have both a lower fitness and a lower fitness and a lower model complexity simultaneously than these ones."

## Discussion


## Related Claims
- [The multi-gene GP system minimized the evolved model to 4 of 6 predictor variables while predicting student failure rate](gpsfarps-minimal-model-four-predictors.md) — related
- [GPSFARPS simulations show fast convergence of the multi-gene GP run at about 30 generations from a specified maximum of 500](gpsfarps-fast-convergence-30-generations.md) — related
- [Reward weight ratio of logic 0.6 to load 0.4 yields a Pareto-optimal trade-off between text quality and load safety](reward-weight-logic-load-pareto-optimal.md) — related
- [The set of Pareto-optimal solutions changed between training and test partitions, making generalisation observable](pareto-set-changed-training-test.md) — related
