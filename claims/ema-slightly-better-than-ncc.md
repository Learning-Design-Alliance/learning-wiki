---
type: claim
title: The EMA method achieves slightly better mastery decisions than NCC, with pronounced advantages for slow-learning logistic scenarios
description: The EMA method achieves slightly better mastery decisions than NCC, with pronounced advantages for slow-learning logistic scenarios
id: ema-slightly-better-than-ncc
aliases: [ema-slightly-better-than-ncc-simulated]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2018
recheck_by: 2021
sources:
  - id: pelánek-and-řihák-2017
    title: "Pelánek and & Řihák 2017"
    q: 1
    i: "?"
    kind: causal
    rigour: 2
  - id: radek-pelanek-and-jiˇrı-ˇrihak-2018
    resource: "https://github.com/adaptive-learning/umap2017-mastery"
    title: "Radek Pel´anek and Jiˇr´ı ˇRih´ak. (2018). Analysis and Design of Mastery Learning Criteria. https://github.com/adaptive-learning/umap2017-mastery"
    author: Radek Pel´anek and Jiˇr´ı ˇRih´ak
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# The EMA method achieves slightly better mastery decisions than NCC, with pronounced advantages for slow-learning logistic scenarios

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r2`, 1 design `r2` · `q1`
> **Currency** · newest study 2018 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2021**: tool and model accuracy changes quickly

## Subclaims

`q1 i?` Across simulated BKT and logistic scenarios, the EMA method achieves slightly better performance than NCC under the wMAD metric, with typically small differences for BKT scenarios and quite pronounced differences for slow-learning logistic scenarios. [→ Pelánek and & Řihák 2017](#pelanek-and-rihak-2017)

`q1 i?` Over simulated data from BKT and logistic models, the EMA mastery criterion with optimized parameters achieves slightly better wMAD than NCC; the difference is small for BKT scenarios but can be quite pronounced for slow-learning logistic scenarios. [→ Radek Pel´anek and Jiˇr´ı ˇRih´ak 2018](#radek-pel-anek-and-jir-rih-ak-2018)

## Evidence

### Pelánek and & Řihák 2017

Radek Pelánek and Jiří Řihák. 2017. Experimental Analysis of Mastery Learning Criteria. In Proceedings of UMAP '17, Bratislava, Slovakia. https://doi.org/10.1145/3079628.3079667

`q1 · i?` · `causal · r2`

Simulation study optimizing EMA parameters and thresholds against an NCC baseline under the wMAD metric across BKT and logistic simulation scenarios. EMA showed 'slightly be/t_ter performance than NCC', with typically small differences for BKT scenarios and pronounced differences for slow-learning logistic scenarios.

> "We see that EMA achieves slightly be/t_ter performance than NCC, for BKT scenarios the diﬀerence is typically small, for scenarios corresponding to slow learning according to the logistic model assumptions the diﬀerence can be quite pronounced."

### Radek Pel´anek and Jiˇr´ı ˇRih´ak 2018

Radek Pel´anek and Jiˇr´ı ˇRih´ak. (2018). Analysis and Design of Mastery Learning Criteria. https://github.com/adaptive-learning/umap2017-mastery

`q1 · i?` · `design · r2`

Simulation study generating 50-answer sequences from six BKT and six logistic scenarios, optimizing EMA parameters (decay α and threshold T) and NCC thresholds against the weighted mean absolute deviation metric. EMA "achieves slightly better performance than NCC", most pronouncedly for slow-learning logistic scenarios.

> "We see that EMA achieves slightly better performance than NCC. For BKT scenarios the diﬀerence is typically small, whereas for scenarios corresponding to slow learning according to the logistic model assumptions the diﬀerence can be quite pronounced."

## Discussion



## Related Claims

- [Even with ground-truth parameters and perfectly matching data, BKT brings no significant improvement over the N consecutive correct mastery criterion](bkt-no-significant-improvement-over-ncc.md) — related
- [Effort-score graph analysis of real data suggests a mastery threshold of 0.95 is a reasonable compromise for the Czech grammar and spelling system.](effort-score-graphs-threshold-0-95.md) — related
- [A tuned exponential moving average criterion can imitate LogisticHMM decisions, but its parameters lack clear interpretation](ema-imitates-logistichmm-parameters-opaque.md) — related
- [The N-consecutive-correct criterion performs well under low observation noise but worse under noisy observations](ncc-criterion-noise-dependence.md) — related
- [The extended EMA mastery criterion works in stable fashion across a wide range of exercises and domains in the Umíme system.](extended-ema-robust-across-exercises.md) — related
