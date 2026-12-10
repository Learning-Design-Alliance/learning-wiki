---
type: research-method
id: bayesian-random-effects-testlet-model
title: Bayesian random effects testlet model
description: "The article's proposed model extends a standard IRT model for dichotomous responses so that examinations that are \"a mixture of independent items and testlets\" can be modeled, adding \"an additional random effect for items nested within the same testlet\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# Bayesian random effects testlet model

> **Research Method** · [All research methods](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 1 study (1 theoretical), `q1` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The article's proposed model extends a standard IRT model for dichotomous responses so that examinations that are "a mixture of independent items and testlets" can be modeled, adding "an additional random effect for items nested within the same testlet". Inference is Bayesian, carried out with a Data Augmented Gibbs Sampler, and the modified model is applied alongside a standard IRT model to a disclosed SAT form data set. The model is the article's answer to the precision overstatement it attributes to conditional independence assumptions.

## Accounts
<!-- How each source describes or uses the method -->
- **Bayesian random effects testlet model adding a random effect for items nested within the same testlet**: The article's proposed model extends a standard IRT model for dichotomous responses so that examinations that are "a mixture of independent items and testlets" can be modeled, adding "an additional random effect for items nested within the same testlet". Inference is Bayesian, carried out with a Data Augmented Gibbs Sampler, and the modified model is applied alongside a standard IRT model to a disclosed SAT form data set. The model is the article's answer to the precision overstatement it attributes to conditional independence assumptions. (Eric T. Bradlow et al. (1999))

### Claims
- [Items within testlets sharing a single common stimulus are unlikely to be conditionally independent given examinee proficiency](../claims/testlet-common-stimuli-local-dependence.md) [+W]
- [IRT models that assume conditional independence overestimate the precision with which examinee proficiency is measured](../claims/conditional-independence-overestimates-proficiency-precision.md) [+W]
- [Simulation results indicate the degree of precision bias is a function of the variability of the testlet effects and of the testlet design](../claims/testlet-precision-bias-depends-on-effect-variability-and-design.md) [~W]

## Related Research Methods
-

## Key Sources
- Eric T. Bradlow, Howard Wainer and Xiaohui Wang. (1999). A Bayesian Random Effects Model for Testlets. Psychometrika, Volume 64, Issue 2. https://doi.org/10.1007/BF02294533
