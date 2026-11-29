---
type: research-method
id: higher-order-latent-trait-models-for-cognitive-diagnosis
title: Higher-order latent trait models for cognitive diagnosis
description: The article names and defines a modeling approach in which higher-order latent traits specify the joint distribution of binary attributes in cognitive diagnosis models, replacing the unrestricted latent class joint distribution.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
---

# Higher-order latent trait models for cognitive diagnosis

> **Research Method** · [All research methods](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 theoretical), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article names and defines a modeling approach in which higher-order latent traits specify the joint distribution of binary attributes in cognitive diagnosis models, replacing the unrestricted latent class joint distribution. It works by treating attributes as "the specific knowledge required for examination performance, and modeling these attributes as arising from a broadly-defined latent trait resembling the theta of item response models." The approach is presented as "based on a plausible model for the relationship between general aptitude and specific knowledge."

## Accounts
<!-- How each source describes or uses the method -->
- **Higher-order latent trait models for cognitive diagnosis: a broadly-defined latent trait induces the joint distribution of binary cognitive attributes**: The article names and defines a modeling approach in which higher-order latent traits specify the joint distribution of binary attributes in cognitive diagnosis models, replacing the unrestricted latent class joint distribution. It works by treating attributes as "the specific knowledge required for examination performance, and modeling these attributes as arising from a broadly-defined latent trait resembling the theta of item response models." The approach is presented as "based on a plausible model for the relationship between general aptitude and specific knowledge." (Jimmy de la Torre et al. (2004))
- **When specific cognitive information is sought but a less informative item response model would be acceptable, prefer a parsimonious higher-order model over an unrestricted attribute joint distribution**: The article recommends structuring cognitive diagnostic assessment so that binary attributes are modeled as arising from a higher-order latent trait rather than an unrestricted joint distribution. This is described as natural "when specific cognitive information is sought but a less informative item response model would be a reasonable alternative." The resulting parsimony makes estimation tractable for a high-dimensional attribute vector. (Jimmy de la Torre et al. (2004))
- **The higher-order DINA model constrains the joint distribution of skills using a higher-order latent trait, reducing computational complexity from exponential to linear growth with the number of attributes.**: The higher-order DINA model assumes that the components of the skills vector are conditionally independent given a general higher-order latent trait, which can be interpreted as a broadly defined general proficiency or overall aptitude in a domain. Instead of estimating 2^K − 1 parameters using the saturated model, only K + 1 parameters are involved, so the number of parameters grows linearly, not exponentially, with K. The EM algorithm does not readily lend itself to this formulation, so MCMC has been used to estimate its parameters. (Jimmy de la Torre (2009))

### Claims
- [Markov chain Monte Carlo algorithms are given for estimating parameters of the higher-order cognitive diagnosis model under selected response distributions](../claims/mcmc-estimation-higher-order-cdm.md) [+W]

## Related Research Methods
-

## Key Sources
- Jimmy de la Torre and Jeffrey A. Douglas. (2004). Higher-Order Latent Trait Models for Cognitive Diagnosis. Psychometrika, Volume 69, Issue 3, September 2004, pp. 333-353. https://doi.org/10.1007/BF02295640
- Jimmy de la Torre. (2009). DINA Model and Parameter Estimation: A Didactic. Journal of Educational and Behavioral Statistics, 34(1), 115-130. https://doi.org/10.3102/1076998607309474
