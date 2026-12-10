---
type: claim
title: Monte Carlo simulations show that allowing λ to vary yields essentially unbiased threshold and slope estimates for N ≥ 480, whereas fixing λ at 0 leaves significant lapse-induced bias that becomes more problematic with increasing N
description: Monte Carlo simulations show that allowing λ to vary yields essentially unbiased threshold and slope estimates for N ≥ 480, whereas fixing λ at 0 leaves significant lapse-induced bias that becomes more problematic wit...
id: variable-lambda-fitting-unbiased-large-n
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2001
recheck_by: 2004
sources:
  - id: wichmann-2001
    resource: "http://users.ox.ac.uk/~sruoxfor/psychofit/"
    title: "Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/"
    author: "Wichmann, F. A., & Hill, N. J."
    q: 2
    i: "?"
    kind: theoretical
    rigour: 3
  - id: wichmann-2001-2
    resource: "http://users.ox.ac.uk/~sruoxfor/psychofit/"
    title: "Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/"
    author: "Wichmann, F. A., & Hill, N. J."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Monte Carlo simulations show that allowing λ to vary yields essentially unbiased threshold and slope estimates for N ≥ 480, whereas fixing λ at 0 leaves significant lapse-induced bias that becomes more problematic with increasing N

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2001 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2004**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across simulated 2AFC data sets fitted by maximum likelihood, the variable-λ fitting regime was essentially unbiased for N ≥ 480 regardless of sampling scheme, while fixed-λ bias was largely independent of N. [→ Wichmann 2001](#wichmann-2001)
`q2 i?` With λ fixed at 0, bias became more problematic as N increased: at N = 960 it was significant for all sampling schemes and virtually all nonzero lapse rates. [→ Wichmann 2001 (2)](#wichmann-2001-2)

## Evidence

### Wichmann 2001

Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/

`q2 · i?` · `theoretical · r3`

Monte Carlo simulations of binomial 2AFC data fitted by maximum likelihood under fixed-λ and variable-λ regimes across several sampling schemes and total trial counts; the variable-λ regime was "essentially unbiasedfor N $ 480, independent of the sampling scheme chosen".

> "The variable-l fitting scheme is essentially unbiasedfor N $ 480, independent of the sampling scheme chosen."

### Wichmann 2001 (2)

Wichmann, F. A., & Hill, N. J. (2001). The psychometric function: I. Fitting, sampling, and goodness of fit. Perception & Psychophysics, 63(8), 1293-1313. http://users.ox.ac.uk/~sruoxfor/psychofit/

`q2 · i?` · `causal · r2`

Same simulation study, fixed-λ regime: "For N 5 960, the bias in threshold and slope estimates is significant for all sampling schemes and virtually all nonzero lapse rates", so increasing observations under fixed λ increases the likelihood of Type I or II errors.

> "For N 5 960, the bias in threshold and slope estimates is significant for all sampling schemes and virtually all nonzero lapse rates."

## Discussion


## Related Claims
- [Fixing the lapse parameter λ at a small nonzero value gives unbiased threshold and slope estimates only when the observer's true lapse rate lies within about .01 of the fixed value](fixed-nonzero-lambda-narrow-unbiased-zone.md) — related
- [A single stimulus-independent lapse at a high-performance sample point dramatically reduces the slope of a psychometric function fitted with λ fixed at zero, while a fit with λ free to vary is barely affected](single-lapse-biases-slope-fixed-lambda-fit.md) — a narrower finding that bears on this claim
