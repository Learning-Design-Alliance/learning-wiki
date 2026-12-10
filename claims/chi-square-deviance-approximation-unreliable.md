---
type: claim
title: The asymptotic χ² approximation to the deviance distribution fails unpredictably for small psychophysical data sets, with the type of error reversing under subtle changes in the generating probabilities
description: The asymptotic χ² approximation to the deviance distribution fails unpredictably for small psychophysical data sets, with the type of error reversing under subtle changes in the generating probabilities
id: chi-square-deviance-approximation-unreliable
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2001
sources:
  - id: wichmann-2001
    resource: "http://users.ox.ac.uk/~sruoxfor/psychofit/"
    title: "Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/"
    author: "Wichmann, F. A., & Hill, N. J."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: wichmann-2001-2
    resource: "http://users.ox.ac.uk/~sruoxfor/psychofit/"
    title: "Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/"
    author: "Wichmann, F. A., & Hill, N. J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: wichmann-2001-3
    resource: "http://users.ox.ac.uk/~sruoxfor/psychofit/"
    title: "Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/"
    author: "Wichmann, F. A., & Hill, N. J."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The asymptotic χ² approximation to the deviance distribution fails unpredictably for small psychophysical data sets, with the type of error reversing under subtle changes in the generating probabilities

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2001 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The χ² approximation to the deviance distribution fails in ways not readily predictable from the generating probabilities, with the error type reversing under subtle changes in those probabilities. [→ Wichmann 2001](#wichmann-2001)
`q2 i?` A subtle change in generating probabilities, holding K and ni constant, shifted the χ² approximation from producing false alarms to producing a large miss rate (PM = 59.6%). [→ Wichmann 2001 (2)](#wichmann-2001-2)
`q2 i?` Monte-Carlo-generated deviance distributions stabilize once the number of replications B reaches 10,000. [→ Wichmann 2001 (3)](#wichmann-2001-3)

## Evidence

### Wichmann 2001

Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/

`q2 · i?` · `causal · r2`

Monte Carlo examples in which the χ² approximation to the deviance distribution failed in different ways; the authors note the type of error is "not predictablein any readily apparent way from the distribution of generating probabilities".

> "the reversal of error type, for the same valuesof K and ni, indicatesthat the type of error is not predictablein any readily apparent way from the distribution of generating probabilities"

### Wichmann 2001 (2)

Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/

`q2 · i?` · `design · r2`

Two Monte Carlo deviance histograms with the same K and ni but slightly different generating probabilities; the second was "shifted to the right, resulting in DPRMS 5 14.18, DPmax 5 18.42, and a large miss rate: PM 5 59.6%".

> "This time, the c2 approximation is shifted to the right, resulting in DPRMS 5 14.18, DPmax 5 18.42, and a large miss rate: PM 5 59.6%."

### Wichmann 2001 (3)

Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/

`q2 · i?` · `design · r2`

Convergence check of Monte Carlo deviance quantiles with increasing numbers of replications B: "For a large range of different values of N, K,andni, we found that for B $ 10,000,D*has stabilized".

> "For a large range of different values of N, K,andni, we found that for B $ 10,000,D*has stabilized."

## Discussion


## Related Claims
- [Deviance is preferable to Pearson's X² for assessing goodness of fit after maximum-likelihood parameter estimation](deviance-preferred-over-pearson-chi-square.md) — related
