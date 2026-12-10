---
type: claim
title: "Cross-validation indicates the epistemic trust model's parameters generalize across datasets and are not overfitted"
description: "Cross-validation indicates the epistemic trust model's parameters generalize across datasets and are not overfitted"
id: cross-validation-epistemic-trust-model
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2010
recheck_by: 2013
sources:
  - id: shafto-et-al-2010
    resource: "https://scholar.google.com/scholar?q=Epistemic+trust+modeling+childrens+reasoning+about+others+knowledge+and+intent"
    title: "Patrick Shafto, Baxter Eaves, Danielle J. Navarro, & Andrew Perfors. (2010). Epistemic trust: Modeling children's reasoning about others' knowledge and intent. https://scholar.google.com/scholar?q=Epistemic+trust+modeling+childrens+reasoning+about+others+knowledge+and+intent"
    author: "Patrick Shafto, Baxter Eaves, Danielle J. Navarro, & Andrew Perfors"
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
  - id: shafto-et-al-2010-2
    resource: "https://scholar.google.com/scholar?q=Epistemic+trust+modeling+childrens+reasoning+about+others+knowledge+and+intent"
    title: "Patrick Shafto, Baxter Eaves, Danielle J. Navarro, & Andrew Perfors. (2010). Epistemic trust: Modeling children's reasoning about others' knowledge and intent. https://scholar.google.com/scholar?q=Epistemic+trust+modeling+childrens+reasoning+about+others+knowledge+and+intent"
    author: "Patrick Shafto, Baxter Eaves, Danielle J. Navarro, & Andrew Perfors"
    q: 1
    i: "?"
    kind: theoretical
    rigour: 3
---

# Cross-validation indicates the epistemic trust model's parameters generalize across datasets and are not overfitted

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · theoretical `r3` · `q1`
> **Currency** · newest study 2010 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2013**: tool and model accuracy changes quickly

## Subclaims
`q1 i?` Cross-validation tests between the Pasquini and Corriveau, Fusaro, & Harris datasets suggest the model's complexity is appropriate and its parameters are not overfitted. [→ Shafto et al. 2010](#shafto-et-al-2010)
`q1 i?` Best-fitting parameters on the Pasquini data (βh = 0.5, βk = 0.7) achieved an overall MSE of 0.03 and correlation of 0.72. [→ Shafto et al. 2010 (2)](#shafto-et-al-2010-2)

## Evidence

### Shafto et al. 2010

Patrick Shafto, Baxter Eaves, Danielle J. Navarro, & Andrew Perfors. (2010). Epistemic trust: Modeling children's reasoning about others' knowledge and intent. https://scholar.google.com/scholar?q=Epistemic+trust+modeling+childrens+reasoning+about+others+knowledge+and+intent

`q1 · i?` · `theoretical · r3`

Appendix B: parameters minimizing mean squared error on one dataset were tested by generalizing to the other; "the parameters generalize well and are not overﬁtted".

> "The cross-validation results suggest that the complexity of the model is appropriate for the data, and that the parameters generalize well and are not overﬁtted."

### Shafto et al. 2010 (2)

Patrick Shafto, Baxter Eaves, Danielle J. Navarro, & Andrew Perfors. (2010). Epistemic trust: Modeling children's reasoning about others' knowledge and intent. https://scholar.google.com/scholar?q=Epistemic+trust+modeling+childrens+reasoning+about+others+knowledge+and+intent

`q1 · i?` · `theoretical · r3`

Appendix B grid search: "The best ﬁtting parameters for the Pasquini data were βh = 0.5 and βk = 0.7, which achieved an overall MSE of 0.03 and overall correlation of 0.72".

> "The best ﬁtting parameters for the Pasquini data were βh = 0.5 and βk = 0.7, which achieved an overall MSE of 0.03 and overall correlation of 0.72."

## Discussion


## Related Claims
- [The single-head base model (Model 1) outperformed the more complex Model 2, suggesting overfitting in the larger architecture](model1-outperforms-complex-model2.md) — related
- [Despite BIC suggesting overfitting, PFA's 7-fold crossvalidated mean absolute deviation shows it generalizes well](pfa-crossvalidation-generalizes.md) — related
