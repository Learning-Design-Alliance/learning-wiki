---
type: research-method
id: latent-principal-stratification
title: Latent principal stratification
description: This is a novel causal-inference framework combining principal stratification with item response theory and latent variable analysis.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
---

# Latent principal stratification

> **Research Method** · [All research methods](index.md)
> **Evidence** · 4 claims (4 for) · 2 studies (2 causal), `q2`–`q3` · 1 of 2 report an effect size · 4 claims rest on one study

## Description
This is a novel causal-inference framework combining principal stratification with item response theory and latent variable analysis. Because students' propensity to master worked sections is never directly observed, the article embeds a Rasch model measuring latent mastery ηT inside the principal stratification model, so that "model-based measurement can account for variation in both the number of sections students work, and which sections students work, in addition to measurement error and missing data in general". The latent variable ηT is a baseline characteristic defined for all students but informed by mastery data only for treated students; the model is fitted simultaneously via MCMC in Stan, integrating over ηT for control students and treated students with missing mastery data.

## Accounts
<!-- How each source describes or uses the method -->
- **Latent principal stratification: embedding an IRT measurement model for a latent intermediate variable within a Bayesian principal stratification model**: This is a novel causal-inference framework combining principal stratification with item response theory and latent variable analysis. Because students' propensity to master worked sections is never directly observed, the article embeds a Rasch model measuring latent mastery ηT inside the principal stratification model, so that "model-based measurement can account for variation in both the number of sections students work, and which sections students work, in addition to measurement error and missing data in general". The latent variable ηT is a baseline characteristic defined for all students but informed by mastery data only for treated students; the model is fitted simultaneously via MCMC in Stan, integrating over ηT for control students and treated students with missing mastery data. (Adam C. Sales et al. (2017))
- **Principal stratification framework for multi-site trials with five ECHS principal strata**: The article defines principal strata as subgroups determined by each student's school type in both the treatment and counterfactual conditions, using "the principal stratiﬁcation framework of Frangakis and Rubin (2002)". Monotonicity (no Defiers) and a No Flip-Floppers assumption reduce nine possible strata to five: ECHS Always Takers, Low-Quality Compliers, High-Quality Compliers, Low-Quality Always Takers, and High-Quality Always Takers. Exclusion restrictions set the always-strata impacts to zero, so the overall ITT decomposes into the two Complier impacts. (Lo-Hua Yuan et al. (2018))
- **Fully Latent Principal Stratification (FLPS) as a causal moderation method integrating behavior-detection outputs**: FLPS is a variant of Principal Stratification for randomized trials in which a subgrouping behavior is observed only in some conditions. The article explains that "FLPS provides a solution to this methodological problem by modeling these behaviors as manifestations of latent student characteristics, which are not observed for students randomized to some conditions but must be estimated." A measurement submodel estimates a latent propensity to game the system, which is imputed for treated students and interacted with treatment indicators in an outcomes submodel to estimate effect heterogeneity. The paper frames combining detection and causal models as a way to move beyond identifying behaviors toward understanding how to respond in ways that positively impact learning. (Vanacore et al. (2024))

### Claims
- [In the CTA1 effectiveness trial, the estimated treatment effect decreases with students' latent propensity to master worked sections, though it remains positive across the observed range](../claims/cta1-effect-decreases-with-mastery-propensity.md) [+M]
- [The observed mastery proportion m̄ confounds mastery propensity with section difficulty (Spearman r = -0.30), whereas the IRT latent variable ηT does not (r = 0.07)](../claims/mbar-confounded-eta-not.md) [+M]
- [Students' propensity to game the system is negatively associated with algebraic learning outcomes](../claims/gaming-propensity-negative-outcome-association.md) [+M]
- [The Delayed Condition shows a likely negative main effect on algebraic knowledge but a likely positive interaction with students' propensity to game the system](../claims/delayed-feedback-positive-interaction-gaming-propensity.md) [+M]

## Related Research Methods

- [Three-method framework for causal analysis of EdTech log data from RCTs: matching, mediation, and principal stratification](three-method-framework-for-causal-analysis-of-edtech-log-data-from-rcts-matching-mediation.md)

## Key Sources
- Adam C. Sales, and John F Pane. (2017). The Role of Mastery Learning in an Intelligent Tutoring System: Principal Stratification on a Latent Variable. https://arxiv.org/abs/1707.09308
- Lo-Hua Yuan, Avi Feller, and Luke W. Miratrix. (2018). Identifying and Estimating Principal Causal Eﬀects in Multi-Site Trials. https://eric.ed.gov/?q=Identifying+and+Estimating+Principal+Causal+Effects+in+Multi-Site+Trials
- Vanacore, K. P., Gurung, A., Sales, A. C., & Heffernan, N. T. (2024). Effect of Gamification on Gamers: Evaluating Interventions for Students Who Game the System. Journal of Educational Data Mining, Volume 16, No 1. https://osf.io/r3nf2/
