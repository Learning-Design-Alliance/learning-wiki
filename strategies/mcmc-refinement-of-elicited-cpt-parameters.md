---
type: strategy
id: mcmc-refinement-of-elicited-cpt-parameters
title: Refine elicited conditional probability tables by placing priors on the projection parameters (normal on d, lognormal on c) and learning them from data via MCMC
description: "The article's forward-looking plan for moving from elicited initial values to data-informed tables: following Mislevy et al."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-29
sources:
  - id: almond-2000
    resource: "https://proceedings.mlr.press/r3/almond01a/almond01a.pdf"
    title: "Almond, R. G., DiBello, L., Jenkins, F., Senturk, D., Mislevy, R. J., Steinberg, L. S., and Yan, D. (2000). Models for Conditional Probability Tables in Educational Assessment. Educational Testing Service, Princeton, NJ. Corresponding author: ralmond@ets.org. https://proceedings.mlr.press/r3/almond01a/almond01a.pdf"
    author: Almond, R. G., DiBello, L., Jenkins, F., Senturk, D., Mislevy, R. J., Steinberg, L. S., and Yan, D
---

# Refine elicited conditional probability tables by placing priors on the projection parameters (normal on d, lognormal on c) and learning them from data via MCMC

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
The article's forward-looking plan for moving from elicited initial values to data-informed tables: following Mislevy et al. (1999), use Markov Chain Monte Carlo (possibly with BUGS) to fit parameters. "W e exp ect the most promis ing approac h is to assign priors to c m/;j and d m/;j based on the v erbally/-v alued assessmen ts of our exp erts/, and then learn these parameters directly", using thirty years of IRT experience to propose reasonable priors (independent normal on d's, lognormal on c's, means at the numerical translations of verbal priors, standard deviations of 1).

## Design Implications

### Context
#### Requirements
- Verbal expert assessments available to set prior means; label indexes centered around 0 helps; pretest data to drive the update
#### Constraints
- Directly updating each conditional probability from observations with Dirichlet priors will probably not lead to good results because many entries will be quite sparse; the structure-function constraint approach does not allow learning the relative scaling of skills

### Target Learners
- examinees in ongoing assessment programs retiring and replacing tasks

### Target Learning Goals
- statistically calibrating evidence models as operational data accumulate

### Affordances
- [Theta Projection Structured Latent Class Method](../research-methods/theta-projection-method.md)

## Related Strategies
- 

## Examples
-

## Key Sources
- Almond, R. G., DiBello, L., Jenkins, F., Senturk, D., Mislevy, R. J., Steinberg, L. S., and Yan, D. (2000). Models for Conditional Probability Tables in Educational Assessment. Educational Testing Service, Princeton, NJ. Corresponding author: ralmond@ets.org. https://proceedings.mlr.press/r3/almond01a/almond01a.pdf
