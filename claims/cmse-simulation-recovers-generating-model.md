---
type: claim
title: In simulation, the CMSE recovers the generating model at better-than-chance levels, with accuracies ranging from .72 to .95
description: In simulation, the CMSE recovers the generating model at better-than-chance levels, with accuracies ranging from .72 to .95
id: cmse-simulation-recovers-generating-model
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-11
evidence_strength: weak
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: wan-sirui-2023
    resource: "https://doi.org/10.1037/dev0001490"
    title: "Wan Sirui, Brick Timothy R., Alvarez-Vargas Daniela, & Bailey Drew H. (2023). Triangulating on Developmental Models with a Combination of Experimental and Non-Experimental Estimates. Developmental Psychology, 59(2). https://doi.org/10.1037/dev0001490"
    author: "Wan Sirui, Brick Timothy R., Alvarez-Vargas Daniela, & Bailey Drew H."
    q: 1
    i: "?"
    kind: causal
    rigour: 2
  - id: wan-sirui-2023-2
    resource: "https://doi.org/10.1037/dev0001490"
    title: "Wan Sirui, Brick Timothy R., Alvarez-Vargas Daniela, & Bailey Drew H. (2023). Triangulating on Developmental Models with a Combination of Experimental and Non-Experimental Estimates. Developmental Psychology, 59(2). https://doi.org/10.1037/dev0001490"
    author: "Wan Sirui, Brick Timothy R., Alvarez-Vargas Daniela, & Bailey Drew H."
    q: 1
    i: "?"
    kind: causal
    rigour: 2
---

# In simulation, the CMSE recovers the generating model at better-than-chance levels, with accuracies ranging from .72 to .95

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q1`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly
> **Design limits** · Wan Sirui 2023: no comparison group · Wan Sirui 2023 (2): no comparison group (read from the study by two models, 2026-12-11)

## Subclaims
`q1 i?` In simulation, CMSE recovered the generating model (AR(2) or RIAR) at better-than-chance levels. [→ Wan Sirui 2023](#wan-sirui-2023)
`q1 i?` Recovery accuracies ranged from .72 to .95 across manipulated data-generating features. [→ Wan Sirui 2023 (2)](#wan-sirui-2023-2)

## Evidence

### Wan Sirui 2023

Wan Sirui, Brick Timothy R., Alvarez-Vargas Daniela, & Bailey Drew H. (2023). Triangulating on Developmental Models with a Combination of Experimental and Non-Experimental Estimates. Developmental Psychology, 59(2). https://doi.org/10.1037/dev0001490

`q1 · i?` · `causal · r2`

Simulation study testing robustness of the CMSE to exclusion-restriction violations: 'the CMSE was able to recover the generating model (i.e., AR(2) or RIAR models in our case) at better-than-chance levels'.

> "We found that, first, the CMSE was able to recover the generating model (i.e., AR(2) or RIAR models in our case) at better-than-chance levels."

### Wan Sirui 2023 (2)

Wan Sirui, Brick Timothy R., Alvarez-Vargas Daniela, & Bailey Drew H. (2023). Triangulating on Developmental Models with a Combination of Experimental and Non-Experimental Estimates. Developmental Psychology, 59(2). https://doi.org/10.1037/dev0001490

`q1 · i?` · `causal · r2`

Simulation accuracy across manipulated data-generating conditions, displayed in Figure S3: 'CMSE performed reasonably consistently across the levels of the manipulated data generating features, with accuracies ranging from .72 to .95'.

> "Second, CMSE performed reasonably consistently across the levels of the manipulated data generating features, with accuracies ranging from .72 to .95 (Figure S3)."

## Discussion


## Related Claims
- [The general polytomous testlet model recovers true item parameters well in simulation, with average correlations of 0.9680, 0.8608, and 0.9982 for discrimination and difficulty parameters](polytomous-testlet-model-good-parameter-recovery.md) — related
- [In DINA simulations with independent attributes, the L1 and SCAD regularized estimators recover the Q-matrix almost without error at sample size 4000, with SCAD outperforming L1](simulation-independent-attributes-qmatrix-recovery.md) — related
- [In exploratory simulations, truncated L1 estimation outperforms L1-regularized (Lasso) estimation in recovering the Q-matrix in most cases](tlp-outperforms-lasso-exploratory-q-matrix-recovery.md) — related
- [In simulation, the MFM prior recovered the true number of latent learner clusters without pre-specification in 90% of replications](mfm-prior-cluster-enumeration-recovery.md) — related
