---
type: strategy
id: partial-correction-models-for-small-samples
title: When sample sizes are modest, prefer partial correction models or alternative estimation strategies over the doubly latent model
description: "For applied contextual studies with small samples, the article recommends falling back from the doubly latent M4 to simpler specifications: \"A viable option to the problem of unstable parameter estimat es based on the..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
sources:
  - id: herbert-w-marsh-2009
    resource: "https://doi.org/10.1080/00273170903333665"
    title: "Herbert W. Marsh, Oliver Lüdtke, Alexander Robitzsch, Ulrich Trautwein, Tihomir Asparouhov, Bengt Muthén, Benjamin Nagengast. (2009). Doubly-Latent Models of School Contextual Effects: Integrating Multilevel and Structural Equation Approaches to Control Measurement and Sampling Error. Multivariate Behavioral Research. https://doi.org/10.1080/00273170903333665"
    author: Herbert W. Marsh, Oliver Lüdtke, Alexander Robitzsch, Ulrich Trautwein, Tihomir Asparouhov, Bengt Muthén, Benjamin Nagengast
---

# When sample sizes are modest, prefer partial correction models or alternative estimation strategies over the doubly latent model

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
For applied contextual studies with small samples, the article recommends falling back from the doubly latent M4 to simpler specifications: "A viable option to the problem of unstable parameter estimat es based on the doubly latent M4 is to consider partial correction models (M 2 and M3), or even the doubly manifest M1, that are substantially less complex ." It also points to the complex design option for single-level models and to Bayesian procedures (e.g., WinBUGS) as "an attractive alternative when samples sizes are small."

## Design Implications

### Context
#### Requirements
- Convergence diagnostics warning researchers when a proper solution is problematic, such as those in Mplus, including increased iterations and random start values
#### Constraints
- Partial correction models introduce bias; the article judges their apparently small bias may be less worrisome than unstable estimates and wide confidence intervals from the doubly latent model, and notes more research is needed on the Bayesian alternative

### Target Learners
- researchers analyzing clustered data with modest numbers of clusters or individuals per cluster

### Target Learning Goals
- obtaining stable, interpretable estimates of contextual effects when full latent correction is not feasible

### Affordances
- [Latent Contextual Models Four Model Set](../research-methods/set-of-four-multilevel-latent-contextual-models-m1m4.md)

## Claims

- [Positive class-level peer spillover effects on mathematics achievement fail to replicate once measurement error is controlled with doubly latent models](../claims/peer-spillover-disappears-doubly-latent-models.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Herbert W. Marsh, Oliver Lüdtke, Alexander Robitzsch, Ulrich Trautwein, Tihomir Asparouhov, Bengt Muthén, Benjamin Nagengast. (2009). Doubly-Latent Models of School Contextual Effects: Integrating Multilevel and Structural Equation Approaches to Control Measurement and Sampling Error. Multivariate Behavioral Research. https://doi.org/10.1080/00273170903333665
