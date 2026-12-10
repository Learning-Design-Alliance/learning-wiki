---
type: claim
title: In synthetic-data simulations the model reconstructs true skill assignments whether expert labels are correct or permuted, with erroneous labels under strong bias the only failure case and more data required when labels are bad
description: In synthetic-data simulations the model reconstructs true skill assignments whether expert labels are correct or permuted, with erroneous labels under strong bias the only failure case and more data required when labe...
id: synthetic-skill-reconstruction-robust-to-label-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2014
recheck_by: 2017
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

# In synthetic-data simulations the model reconstructs true skill assignments whether expert labels are correct or permuted, with erroneous labels under strong bias the only failure case and more data required when labels are bad

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q1`
> **Currency** · newest study 2014 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2017**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` The model reconstructed true skill labelings well whether expert labels were correct or permuted; reconstruction faltered only when bias was strong and expert labels were erroneous. [→ Lindsey et al. 2014](#lindsey-et-al-2014)
`q1 i?` With good expert labels, reconstruction was near perfect with Nstudent ≥ 100 and an Nexercise:Nskill ratio of at least 10; with bad labels, more data was required. [→ Lindsey et al. 2014 (2)](#lindsey-et-al-2014-2)

## Evidence

### Lindsey et al. 2014

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q1 · i?` · `design · r2`

Synthetic-data simulation (§4.2, Fig. 1c) with expert labels either true or permuted: the model "does an outstanding job of reconstructing the true labeling whether the expert labels are correct or not", faltering "only when the bias β is strong and the expert labels are erroneous."

> "does an outstanding job of reconstructing the true labeling whether the expert labels are correct or not. Only when the bias β is strong and the expert labels are erroneous does the model's reconstruction performance falter."

### Lindsey et al. 2014 (2)

Robert V. Lindsey, Mohammad Khajah, Michael C. Mozer. (2014). Automatic Discovery of Cognitive Skills to Improve the Prediction of Student Learning. https://scholar.google.com/scholar?q=Automatic+Discovery+of+Cognitive+Skills+to+Improve+the+Prediction+of+Student+Learning

`q1 · i?` · `design · r2`

Larger synthetic simulation (§4.2, Fig. 2) varying numbers of students, exercises, and skills: "skill reconstruction is near perfect with Nstudent ≥ 100 and an Nexercise : Nskill ratio of at least 10" with good labels; with bad labels, "more data is required."

> "With a good expert labeling, skill reconstruction is near perfect with Nstudent ≥ 100 and an Nexercise : Nskill ratio of at least 10. With a bad expert labeling, more data is required to obtain accurate reconstructions, say, Nstudent ≥ 200."

## Discussion


## Related Claims
- [In WCRP sampling, increasing expert-labeling bias improves recovery of expert skills independent of α′, and α′ affects the number of induced skills only when bias is weak](wcrp-bias-and-concentration-effects.md) — reports the opposite
