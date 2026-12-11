---
type: research-method
id: conditional-persistence-rate-framework
title: Conditional persistence rate framework
description: The article introduces a meta-regression framework in which follow-up effect sizes on a skill are regressed on post-test effect sizes for the same skill.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-01
---

# Conditional persistence rate framework

> **Research Method** · [All research methods](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 quant-synthesis), `q3` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The article introduces a meta-regression framework in which follow-up effect sizes on a skill are regressed on post-test effect sizes for the same skill. The slope term, called the "conditional persistence rate," captures "the component of a follow-up intervention effect on skill X that is driven by post-test intervention effects on skill X." The intercept represents effects of other factors uncorrelated with post-test impacts. The framework embraces non-linearity of fadeout by fitting separate models at three follow-up periods.

## Accounts
<!-- How each source describes or uses the method -->
- **Conditional persistence rate framework: meta-regression of follow-up impacts on post-test impacts decomposed into slope and intercept**: The article introduces a meta-regression framework in which follow-up effect sizes on a skill are regressed on post-test effect sizes for the same skill. The slope term, called the "conditional persistence rate," captures "the component of a follow-up intervention effect on skill X that is driven by post-test intervention effects on skill X." The intercept represents effects of other factors uncorrelated with post-test impacts. The framework embraces non-linearity of fadeout by fitting separate models at three follow-up periods. (Hart et al. (2024))
- **Conditional persistence rate meta-regression model of fadeout**: The article's modeling framework regresses follow-up effect sizes on post-test effect sizes for the same aligned construct-measure group, estimating two parameters read together: a slope the article calls the conditional persistence rate, which is "inherently conditioned on post-test impact magnitude" and captures the skill-specific contribution to the follow-up effect, and an intercept capturing factors uncorrelated with post-test effects. Separate linear random-effects meta-regressions were fit for three follow-up bins (6-12 months, 1-2 years, beyond 2 years) using the metafor package in R, with study-level random effects and cluster-robust standard errors. (Hart et al. (2024))

### Claims
- [Intervention impacts on both social-emotional and cognitive skills demonstrate fadeout, especially for interventions that produced larger initial effects](../claims/fadeout-both-skill-types-larger-effects-fade-more.md) [+M]
- [A small positive follow-up effect is observed, on average, beyond what is predicted by the post-test impact](../claims/positive-intercept-beyond-post-test-prediction.md) [+M]
- [Post-test impacts predicted 6- to 12-month follow-up impacts at a similar conditional persistence rate across outcome types (slope 0.45; outcome-type interaction non-significant)](../claims/similar-conditional-persistence-6-12-months.md) [+M]
- [At 1- to 2-year follow-up, post-test impacts showed little overall predictive association, with cognitive skills if anything more predictive than social-emotional skills (both non-significant)](../claims/lower-persistence-1-2-years-cognitive-greater.md) [+M]

## Related Research Methods
-

## Key Sources
- Hart, E. R., Bailey, D. H., Luo, S., Sengupta, P., & Watts, T. W. (2024). Fadeout and Persistence of Intervention Impacts on Social-Emotional and Cognitive Skills in Children and Adolescents: A Meta-Analytic Review of Randomized Controlled Trials. Psychological Bulletin. https://doi.org/10.1037/bul0000450
