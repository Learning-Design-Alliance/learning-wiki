---
type: research-method
id: nonlinear-mixed-effects-bayesian-learning-curve-modeling
title: Nonlinear mixed-effects Bayesian learning-curve modeling
description: "A fully disaggregated nonlinear Bayesian mixed-effects model, implemented in the R package brms, estimating each participant's initial accuracy, rate of change (a time constant), and asymptotic accuracy as a continuous function of trial number, with an exponential change curve bounded via logistic-r"
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
---

# Nonlinear mixed-effects Bayesian learning-curve modeling

> **Research Method** · [All research methods](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 2 studies (1 causal, 1 associational), `q3` · 0 of 2 report an effect size · 4 claims rest on one study

## Description
A fully disaggregated nonlinear Bayesian mixed-effects model, implemented in the R package brms, estimating each participant's initial accuracy, rate of change (a time constant), and asymptotic accuracy as a continuous function of trial number, with an exponential change curve bounded via logistic-regression link functions. Fixed effects of task order and feedback were included and found not reliable on their own. The authors state it "prevents the conﬂation of components of learning inherent in many other forms of learning estimates".

## Accounts
<!-- How each source describes or uses the method -->
- **Nonlinear mixed-effects Bayesian regression model of WM trajectory components**: A fully disaggregated nonlinear Bayesian mixed-effects model, implemented in the R package brms, estimating each participant's initial accuracy, rate of change (a time constant), and asymptotic accuracy as a continuous function of trial number, with an exponential change curve bounded via logistic-regression link functions. Fixed effects of task order and feedback were included and found not reliable on their own. The authors state it "prevents the conﬂation of components of learning inherent in many other forms of learning estimates". (Aaron Cochrane et al. (2021))
- **Hierarchical Bayesian modeling as a methodological solution to averaging distortion and complexity-driven model selection failures in forgetting research**: The article proposes that inconsistent findings about the forgetting curve stem from measurement noise, averaging over participants, and model selection ignoring differential complexity. Hierarchical models estimated by MCMC (WinBUGS) pool individual parameter estimates around a common mean: "Hierarchical models, which do not average data but have the advantages of group level analysis in terms of reduced measurement noise, oﬀer a poten tial solution to this dilemma." Bayesian information criteria computed from posterior deviances additionally penalize complexity, including shrinkage-related complexity. (Averell et al. (2009))

### Claims
- [Drift rate increases as a continuous exponential function of cumulative trial number across four days of perceptual training](../claims/drift-rate-continuous-exponential-cumulative-trials.md) [+W]
- [By maximum-likelihood deviance, the exponential forgetting function fits best at group and individual levels](../claims/ml-deviance-exponential-best-fit-forgetting.md) [+M]
- [Bayesian model selection favoring the power function of forgetting under both explicit and implicit instructions](../claims/bayesian-model-selection-favors-power-forgetting-function.md) [+M]
- [Model selection results are less consistent when only first-session (within-session) lags are analyzed, with the exponential preferred overall](../claims/within-session-forgetting-exponential-preferred.md) [~M]

## Related Research Methods
-

## Key Sources
- Aaron Cochrane and C. Shawn Green. (2021). Trajectories of performance change indicate multiple dissociable links between working memory and fluid intelligence. npj Science of Learning. https://doi.org/10.1038/s41539-021-00111-w
- Averell, L., & Heathcote, A. (2009). The Form of the forgetting curve and the Fate of memories. University of Newcastle. https://www.newcastle.edu.au
