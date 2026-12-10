---
type: claim
title: In WCRP sampling, increasing expert-labeling bias improves recovery of expert skills independent of α′, and α′ affects the number of induced skills only when bias is weak
description: In WCRP sampling, increasing expert-labeling bias improves recovery of expert skills independent of α′, and α′ affects the number of induced skills only when bias is weak
id: wcrp-bias-and-concentration-effects
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2014
sources:
  - id: lindsey-et-al-2014
    resource: "https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    title: "Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    author: Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer
    q: 1
    i: "?"
    kind: design
    rigour: 2
  - id: lindsey-et-al-2014-2
    resource: "https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    title: "Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning"
    author: Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In WCRP sampling, increasing expert-labeling bias improves recovery of expert skills independent of α′, and α′ affects the number of induced skills only when bias is weak

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` As β increases, recovered skills better approximate the expert (true) skills, independent of α′. [→ Lindsey et al. 2014](#lindsey-et-al-2014)
`q1 i?` α′ affected the number of occupied tables (induced skills) only when the bias was weak. [→ Lindsey et al. 2014 (2)](#lindsey-et-al-2014-2)

## Evidence

### Lindsey et al. 2014

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q1 · i?` · `design · r2`

Simulation sampling from the WCRP (§4.1, Fig. 1a) with synthetic ground-truth assignments, scored by a reconstruction score: "As β increases, the recovered skills better approximate the expert (true) skills, independent of α′."

> "As β increases, the recovered skills better approximate the expert (true) skills, independent of α′."

### Lindsey et al. 2014 (2)

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q1 · i?` · `design · r2`

Same WCRP sampling simulation (Fig. 1b): the article reports "the expected interaction between α′ and β on the number of occupied tables (induced skills): only when the bias is weak does α′ have an eﬀect."

> "Figure 1b shows the expected interaction between α′ and β on the number of occupied tables (induced skills): only when the bias is weak does α′ have an eﬀect."

## Discussion


## Related Claims
- [Expert-provided skill labels add little predictive value: ignoring them entirely (WCRP(0)) performs nearly as well as biasing toward them, with a reliable advantage only on Geometry](expert-labels-little-prediction-value.md) — related
- [In synthetic-data simulations the model reconstructs true skill assignments whether expert labels are correct or permuted, with erroneous labels under strong bias the only failure case and more data required when labels are bad](synthetic-skill-reconstruction-robust-to-label-quality.md) — reports the opposite
- [Data-inferred skills (WCRP(β)) support better cross-validated performance prediction than expert-provided skills on three of five tutoring datasets and beat single-skill and exercise-specific baselines on all five](wcrp-outperforms-expert-skills-three-of-five.md) — related
