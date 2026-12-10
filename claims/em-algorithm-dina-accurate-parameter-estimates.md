---
type: claim
title: The EM algorithm for the DINA model provides accurate parameter estimates in simulation, with estimated standard errors faithfully reflecting the variability of the estimates across samples.
description: The EM algorithm for the DINA model provides accurate parameter estimates in simulation, with estimated standard errors faithfully reflecting the variability of the estimates across samples.
id: em-algorithm-dina-accurate-parameter-estimates
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
evidence_strength: moderate
newest_evidence: 2009
sources:
  - id: jimmy-de-la-torre-2009
    resource: "https://doi.org/10.3102/1076998607309474"
    title: "Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474"
    author: Jimmy de la Torre
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
  - id: jimmy-de-la-torre-2009-2
    resource: "https://doi.org/10.3102/1076998607309474"
    title: "Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474"
    author: Jimmy de la Torre
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
---

# The EM algorithm for the DINA model provides accurate parameter estimates in simulation, with estimated standard errors faithfully reflecting the variability of the estimates across samples.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q2`
> **Currency** · newest study 2009 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In a simulation study, the EM algorithm provided accurate parameter estimates, with all estimates except one identical to the generating values, and estimated standard errors close to the empirical standard deviations. [→ Jimmy de la Torre 2009](#jimmy-de-la-torre-2009)

## Evidence

### Jimmy de la Torre 2009

Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474

`q2 · i?` · `theoretical · r3`

Simulation study of the EM algorithm for the DINA model: "The simulation data employed 2,000 examinees, 30 items, and 5 attributes, with all the slip and guessing parameters equal to 0.2." One hundred data sets were simulated and analyzed; the article reports that all parameter estimates except one were identical to the generating values of 0.20.

> "The simulation data employed 2,000 examinees, 30 items, and 5 attributes, with all the slip and guessing parameters equal to 0.2."

### Jimmy de la Torre 2009 (2)

Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474

`q2 · i?` · `theoretical · r3`

Results across the 100 replications: "All the parameter estimates, except that of ^s25 = 0:21, were identical to the generating values of 0.20." The article also reports the mean standard errors were close to the empirical standard deviations, with the estimated standard error only about 2% more conservative than the empirical standard error.

> "All the parameter estimates, except that of ^s25 = 0:21, were identical to the generating values of 0.20."

## Discussion


## Related Claims
- [For the fraction subtraction data, the EM and MCMC algorithms for the DINA and HO-DINA models provide remarkably similar estimates, indicating the higher-order constraint is reasonable for these data.](em-mcmc-similar-estimates-fraction-subtraction.md) — related
- [A Bayesian DINA model converges successfully on educational response data with 91.3% sparsity where the EM algorithm failed](bayesian-dina-converges-sparse-data.md) — related
- [EM-algorithm-based computing procedures make marginal maximum likelihood estimation of item parameters practical](em-algorithm-makes-mml-practical.md) — a broader claim this one bears on
- [Markov chain Monte Carlo algorithms are given for estimating parameters of the higher-order cognitive diagnosis model under selected response distributions](mcmc-estimation-higher-order-cdm.md) — related
- [Monte Carlo evidence supports parameter recovery accuracy for the Bayesian DINA Q-matrix estimation algorithm](monte-carlo-evidence-dina-q-parameter-recovery.md) — related
