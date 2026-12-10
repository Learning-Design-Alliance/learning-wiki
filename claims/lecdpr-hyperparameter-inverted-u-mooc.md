---
type: claim
title: LECDPR hyperparameters on MOOC show inverted-U sensitivity, with performance peaking at wtarget 0.88, mask ratio 0.22, and learning rate 2.8e-5
description: LECDPR hyperparameters on MOOC show inverted-U sensitivity, with performance peaking at wtarget 0.88, mask ratio 0.22, and learning rate 2.8e-5
id: lecdpr-hyperparameter-inverted-u-mooc
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xiao-et-al-2026
    resource: "https://github.com/lecdpr/LECDPR"
    title: "Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR"
    author: Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: xiao-et-al-2026-2
    resource: "https://github.com/lecdpr/LECDPR"
    title: "Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR"
    author: Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: xiao-et-al-2026-3
    resource: "https://github.com/lecdpr/LECDPR"
    title: "Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR"
    author: Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LECDPR hyperparameters on MOOC show inverted-U sensitivity, with performance peaking at wtarget 0.88, mask ratio 0.22, and learning rate 2.8e-5

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` As the fusion target weight wtarget rises from 0.5 to 0.9, MOOC performance rises then drops, peaking at 0.88. [→ Xiao et al. 2026](#xiao-et-al-2026)
`q2 i?` ACC and F1 form an inverted U shape across learning rates 1e-5 to 7e-5, peaking at 2.8e-5. [→ Xiao et al. 2026 (2)](#xiao-et-al-2026-2)
`q2 i?` Raising the mask ratio from 0.15 to 0.25 improves performance, peaking at 0.22. [→ Xiao et al. 2026 (3)](#xiao-et-al-2026-3)

## Evidence

### Xiao et al. 2026

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `design · r2`

Hyperparameter analysis on MOOC (Figure 6): as the fusion target weight rises from 0.5 to 0.9, 'performance rises and then drops, peaking at 0.88', which the authors say best balances semantic sufficiency and structural consistency.

> "When wtarget increases from 0.5 to 0.9, performance rises and then drops, peaking at 0.88."

### Xiao et al. 2026 (2)

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `design · r2`

Learning-rate sweep on MOOC within 1e-5 to 7e-5: ACC and F1 form 'an inverted U shape curve, peaking at 2.8e-5'; below 1e-5 convergence is slow, above 5e-5 the loss oscillates.

> "The learning rate lr varies within 1e-5 to 7e-5, with ACC and F1 forming an inverted U shape curve, peaking at 2.8e-5."

### Xiao et al. 2026 (3)

Kui Xiao, Lele Zheng, Xiaoxue He, Miao Zhang, Zhifang Huang, Yan Zhang. (2026). LECDPR: LLM Enhancement and Concept-Document Interactive Modeling for Prerequisite Relation Prediction. Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26). https://github.com/lecdpr/LECDPR

`q2 · i?` · `design · r2`

Mask-ratio sweep on MOOC: raising the ratio from 0.15 to 0.25 'improves performance, peaking at 0.22'; too few masks weaken correspondence learning and too many destabilize convergence.

> "Raising mask ratio from 0.15 to 0.25 improves performance, peaking at 0.22."

## Discussion


## Related Claims
- [Diagnostic model performance remains relatively stable across moderate hyperparameter ranges, with 8 attention heads and a 512 hidden dimension yielding optimal results](hyperparameter-stability-oral-diagnostic-model.md) — related
- [LECDPR outperforms ten baselines on ACC, AUC and F1 across the UCD, LectureBank and MOOC prerequisite-prediction benchmarks](lecdpr-outperforms-baselines-three-datasets.md) — related
