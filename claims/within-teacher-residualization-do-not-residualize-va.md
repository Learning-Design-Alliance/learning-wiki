---
type: claim
title: When covariate effects on long-term outcomes are estimated using within-teacher variation, residualizing teacher value-added with respect to covariates yields an inconsistent estimate of the value-added effect
description: When covariate effects on long-term outcomes are estimated using within-teacher variation, residualizing teacher value-added with respect to covariates yields an inconsistent estimate of the value-added effect
id: within-teacher-residualization-do-not-residualize-va
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-24
evidence_strength: weak
newest_evidence: 2017
recheck_by: 2020
sources:
  - id: raj-chetty-2015
    resource: "https://doi.org/10.1257/aer.20170108"
    title: "Chetty, R., Friedman, J. N., & Rockoff, J. E. (2017). Measuring the Impacts of Teachers: Reply. *American Economic Review*, 107(6), 1685-1717. https://doi.org/10.1257/aer.20170108"
    author: "Chetty, R., Friedman, J. N., & Rockoff, J. E."
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# When covariate effects on long-term outcomes are estimated using within-teacher variation, residualizing teacher value-added with respect to covariates yields an inconsistent estimate of the value-added effect

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · theoretical `r3` · `q1`
> **Currency** · newest study 2017 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2020**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Under the stated model, the within-teacher fixed-effects coefficient on covariates converges to the true βY, so regressing the outcome residual on unresidualized VA yields a consistent estimate of κ, whereas using residualized VA yields an inconsistent estimate. [→ Raj Chetty 2015](#raj-chetty-2015)

## Evidence

### Raj Chetty 2015

Chetty, R., Friedman, J. N., & Rockoff, J. E. (2017). Measuring the Impacts of Teachers: Reply. *American Economic Review*, 107(6), 1685-1717. https://doi.org/10.1257/aer.20170108

`q1 · i?` · `theoretical · r3`

Analytical derivation in Online Appendix B under the stated earnings model and selection-on-observables assumption. It shows that because the within-teacher estimator is "mechanically uncorrelated with variation in mj", residualizing VA with respect to covariates would instead produce an inconsistent estimate of κ.

> "the coeﬃcient bY f is identiﬁed purely from within-teacher variation in Xit that is mechanically uncorrelated with variation in mj . Therefore, under the model in (1), the coeﬃcient bY f converges to βY and hence regressing Y ∗ i − bY f Xit on mj yields a consistent estimate of κ"

## Discussion


## Related Claims
- [Estimates of teachers' long-term impacts are downward-biased in multivariable regressions when VA is measured with error and correlated with covariates, while two-step within-teacher residualization recovers the true effect](multivariable-regression-attenuates-long-term-va-effects.md) — related
- [Teacher value-added estimates are highly correlated across model specifications that differ in student and peer control variables](vam-estimates-highly-correlated-across-specifications.md) — related
- [The working paper examines the sensitivity and precision of teacher value-added estimates under specifications differing in student-level, peer-level, and double-lagged achievement controls](vam-sensitivity-student-peer-controls-examined.md) — related
- [Controls for prior achievement are the most important covariates in value-added models, and omitting them raises estimated bias substantially](prior-achievement-controls-most-important-vam.md) — related
- [Contemporary teacher value-added measures may overstate teachers' ability to influence ultimate student knowledge because they conflate short-term and long-term knowledge](value-added-conflates-short-long-term-knowledge.md) — related
