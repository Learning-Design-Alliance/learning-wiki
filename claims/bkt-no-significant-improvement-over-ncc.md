---
type: claim
title: Even with ground-truth parameters and perfectly matching data, BKT brings no significant improvement over the N consecutive correct mastery criterion
description: Even with ground-truth parameters and perfectly matching data, BKT brings no significant improvement over the N consecutive correct mastery criterion
id: bkt-no-significant-improvement-over-ncc
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
sources:
  - id: pelánek-and-řihák-2017
    title: "Pelánek and & Řihák 2017"
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# Even with ground-truth parameters and perfectly matching data, BKT brings no significant improvement over the N consecutive correct mastery criterion

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` Even in the best case where data perfectly correspond to BKT model assumptions and optimal ground-truth parameters are used, BKT does not bring significant improvement over the basic NCC mastery criterion. [→ Pelánek and & Řihák 2017](#pelanek-and-rihak-2017)

## Evidence

### Pelánek and & Řihák 2017

Radek Pelánek and Jiří Řihák. 2017. Experimental Analysis of Mastery Learning Criteria. In Proceedings of UMAP '17, Bratislava, Slovakia. https://doi.org/10.1145/3079628.3079667

`q1 · i?` · `design · r2`

Simulation experiment comparing BKT mastery decisions (using optimal ground-truth parameters) with NCC over simulated BKT scenarios, with thresholds optimized by grid search on the wMAD metric over 10 000 simulated learners per set. BKT was typically better on wMAD but the 'diﬀerence is not large', and mastery-decision correlations were 'typically very high'.

> "With respect to wMAD, BKT is typically be/t_ter, but the diﬀerence is not large. /T_he correlation between mastery decisions is typically very high."

## Discussion


## Related Claims
- [The exponential moving average method achieves slightly better mastery decisions than N consecutive correct on simulated data, with the largest gains for slow-learning logistic scenarios.](ema-slightly-better-than-ncc.md) — related
- [The N-consecutive-correct criterion performs well under low observation noise but worse under noisy observations](ncc-criterion-noise-dependence.md) — related
- [A tuned exponential moving average criterion can imitate LogisticHMM decisions, but its parameters lack clear interpretation](ema-imitates-logistichmm-parameters-opaque.md) — related
