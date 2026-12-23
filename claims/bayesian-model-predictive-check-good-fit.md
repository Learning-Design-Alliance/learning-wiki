---
type: claim
title: The Bayesian model showed good predictive correspondence with observed data and no overfitting
description: The Bayesian model showed good predictive correspondence with observed data and no overfitting
id: bayesian-model-predictive-check-good-fit
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: moreah-zisquit-2025
    resource: "https://doi.org/10.1007/s10055-025-01131-2"
    title: "Moreah Zisquit, Anat B. Klomek, Alon Shoa, Mel Slater, Bernhard Spanlang, Doron Friedman. (2025). Intrapersonal emotion regulation training in virtual reality: embodying self-talk. Virtual Reality 29:61. https://doi.org/10.1007/s10055-025-01131-2"
    author: Moreah Zisquit, Anat B. Klomek, Alon Shoa, Mel Slater, Bernhard Spanlang, Doron Friedman
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The Bayesian model showed good predictive correspondence with observed data and no overfitting

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Pseudo-random observations generated from the posterior corresponded well with observed data, and leave-one-out checks indicated no overfitting. [→ Moreah Zisquit 2025](#moreah-zisquit-2025)

## Evidence

### Moreah Zisquit 2025

Moreah Zisquit, Anat B. Klomek, Alon Shoa, Mel Slater, Bernhard Spanlang, Doron Friedman. (2025). Intrapersonal emotion regulation training in virtual reality: embodying self-talk. Virtual Reality 29:61. https://doi.org/10.1007/s10055-025-01131-2

`q2 · i?` · `causal · r2`

Posterior predictive check comparing generated pseudo-random observations with observed values (Table 3 reports Pearson correlations, e.g., erq_supress 0.67, 95% CI 0.47–0.80); leave-one-out Pareto K estimates were < 0.7, indicating no overfitting.

> "Overall, there is a good correspondence between these pseudo-random observations and the true observations, indicating that the model performs well (it can be used to generate new data that is similar to the observed data)."

## Discussion


## Related Claims
- [A Bayesian inference model positively predicted participants' judgmental posterior probabilities in Experiment 1, outperforming a frequency-tracking baseline under a rigorous test](bayesian-model-predicts-norm-judgments.md) — related
- [The Bayesian inference model also positively predicted judgments in Experiment 2 with deviant behaviors present, and the frequency-tracking model failed the rigorous test](bayesian-model-predicts-judgments-with-deviant-behaviors.md) — related
