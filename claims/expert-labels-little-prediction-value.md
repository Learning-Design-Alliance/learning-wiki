---
type: claim
title: "Expert-provided skill labels add little predictive value: ignoring them entirely (WCRP(0)) performs nearly as well as biasing toward them, with a reliable advantage only on Geometry"
description: "Expert-provided skill labels add little predictive value: ignoring them entirely (WCRP(0)) performs nearly as well as biasing toward them, with a reliable advantage only on Geometry"
id: expert-labels-little-prediction-value
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2014
recheck_by: 2017
sources:
  - id: lindsey-et-al-2014
    resource: "https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    title: "Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    author: Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: lindsey-et-al-2014-2
    resource: "https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    title: "Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    author: Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# Expert-provided skill labels add little predictive value: ignoring them entirely (WCRP(0)) performs nearly as well as biasing toward them, with a reliable advantage only on Geometry

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · associational `r2` · `q2`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` WCRP(0), which ignores expert labels, performs nearly as well as WCRP(β); only on Geometry was WCRP(β) reliably better (t(49) = 5.32, p < .00001). [→ Lindsey et al. 2014](#lindsey-et-al-2014)
`q2 i?` Inferred bias values indicated the expert assignments were useful for Geometry and Spanish but less so for the other datasets. [→ Lindsey et al. 2014 (2)](#lindsey-et-al-2014-2)

## Evidence

### Lindsey et al. 2014

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q2 · i?` · `design · r2`

Cross-validated AUC evaluation (§4.3): the no-bias variant ignoring expert labels "performs nearly as well as WCRP(β)", and only on Geometry was the biased variant "reliably better (two-tailed t-test with t(49) = 5.32, p < .00001)".

> "Surprisingly, WCRP(0), which ignores the expert-provided skills, performs nearly as well as WCRP(β). Only for Geometry was WCRP(β) reliably better (two-tailed t-test with t(49) = 5.32, p < .00001)."

### Lindsey et al. 2014 (2)

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q2 · i?` · `associational · r2`

Same cross-validated evaluation, with inferred bias values (Table 1) explaining the pattern: "the model infers that the expert skill assignments are useful for Geometry and Spanish, but less so for the other datasets."

> "The inferred β values do a good job of indicating where WCRP(β) outperforms expert: the model infers that the expert skill assignments are useful for Geometry and Spanish, but less so for the other datasets."

## Discussion


## Related Claims
- [Wcrp Outperforms Expert Skills Three Of Five](wcrp-outperforms-expert-skills-three-of-five.md)
- [In WCRP sampling, increasing expert-labeling bias improves recovery of expert skills independent of α′, and α′ affects the number of induced skills only when bias is weak](wcrp-bias-and-concentration-effects.md) — related
