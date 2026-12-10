---
type: claim
title: Ignoring a linear item-position effect biases item difficulties upward, while the position model recovers the effect well under random item ordering
description: Ignoring a linear item-position effect biases item difficulties upward, while the position model recovers the effect well under random item ordering
id: simulation-position-effect-recovery-and-bias
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2013
recheck_by: 2016
sources:
  - id: debeer-2013
    resource: "https://onlinelibrary.wiley.com/journal/17453984"
    title: "Debeer, D., & Janssen, R. (2013). Modeling Item-Position Effects Within an IRT Framework. Journal of Educational Measurement, 50(2), 164-185. https://onlinelibrary.wiley.com/journal/17453984"
    author: "Debeer, D., & Janssen, R."
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: debeer-2013-2
    resource: "https://onlinelibrary.wiley.com/journal/17453984"
    title: "Debeer, D., & Janssen, R. (2013). Modeling Item-Position Effects Within an IRT Framework. Journal of Educational Measurement, 50(2), 164-185. https://onlinelibrary.wiley.com/journal/17453984"
    author: "Debeer, D., & Janssen, R."
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# Ignoring a linear item-position effect biases item difficulties upward, while the position model recovers the effect well under random item ordering

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q1`
> **Currency** · newest study 2013 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2016**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` When the position effect is not taken into account, item difficulties are overestimated, increasingly so for larger simulated position effects. [→ Debeer 2013](#debeer-2013)
`q1 i?` No differences in recovery of person parameters were found between the Rasch model and the position model in any condition. [→ Debeer 2013 (2)](#debeer-2013-2)

## Evidence

### Debeer 2013

Debeer, D., & Janssen, R. (2013). Modeling Item-Position Effects Within an IRT Framework. Journal of Educational Measurement, 50(2), 164-185. https://onlinelibrary.wiley.com/journal/17453984

`q1 · i?` · `theoretical · r3`

In the same simulation, fitting a plain Rasch model to data generated with a position effect yielded biased item parameters: difficulties were "overestimated when the position effect is not taken into account", with overestimation growing with the size of the simulated effect.

> "This implies that the item difficulties are overestimated when the position effect is not taken into account. This overestimation increases with the size of the simulated position effect."

### Debeer 2013 (2)

Debeer, D., & Janssen, R. (2013). Modeling Item-Position Effects Within an IRT Framework. Journal of Educational Measurement, 50(2), 164-185. https://onlinelibrary.wiley.com/journal/17453984

`q1 · i?` · `theoretical · r3`

Recovery of person parameters in the simulation: "No differences concerning the RMSE and bias of the person parameters" were found between the plain Rasch model and the true position model in any condition.

> "No differences concerning the RMSE and bias of the person parameters were found between the two models in any of the conditions."

## Discussion


## Related Claims
- [Ignoring testlet effects by fitting a unidimensional 2PL model produced mild shrinkage of item intercept and loading estimates toward zero relative to the bifactor model](ignoring-testlet-effects-shrinks-parameter-estimates.md) — related
- [In operational reading-test data, item parameter estimates from a standard 2PL/GPCM that ignores local dependence closely match those from the testlet model (average correlations 0.9893 and 0.9978)](local-dependence-small-impact-item-parameters-real-data.md) — related
