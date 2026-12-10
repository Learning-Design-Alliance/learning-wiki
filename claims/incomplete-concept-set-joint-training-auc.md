---
type: claim
title: Joint training with an incomplete concept set (M2) yields downstream AUC 0.999 versus 0.875 for a standard network using ground-truth hard labels
description: Joint training with an incomplete concept set (M2) yields downstream AUC 0.999 versus 0.875 for a standard network using ground-truth hard labels
id: incomplete-concept-set-joint-training-auc
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2021
recheck_by: 2024
sources:
  - id: mahinpei-2021
    resource: "https://arxiv.org/abs/2106.13314"
    title: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314"
    author: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Joint training with an incomplete concept set (M2) yields downstream AUC 0.999 versus 0.875 for a standard network using ground-truth hard labels

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A jointly trained CBM with an incomplete concept set (M2) reaches AUC 0.999 on the downstream task, whereas a standard network trained on ground-truth hard labels x+ and y+ obtains AUC 0.875. [→ Mahinpei 2021](#mahinpei-2021)

## Evidence

### Mahinpei 2021

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Toy-data experiment with three independent binary concepts generating the label: the jointly trained two-node CBM (M2) attains "an AUC of 0.999 on the downstream task" while a standard network trained on ground-truth hard labels x+ and y+ obtains 0.875.

> "M2 is able to achieve an AUC of 0.999 on the downstream task, whereas a standard neural network trained to predict the task labels using the ground-truth hard labels x+ and y+ obtains an AUC of 0.875."

## Discussion


## Related Claims
- [Bottleneck dimensions are impure: aligned dimensions predict non-aligned concepts (AUC greater than 0.6), incomplete concept sets worsen leakage, and added latent dimensions fail to align](concept-entanglement-bottleneck-dimensions.md) — related
- [In a synthetic three-concept task, a sequentially trained concept model reaches 95.9% downstream accuracy versus 74.5% from true concept labels, and its performance depends on activation choices](synthetic-sequential-concept-model-accuracy-gap.md) — related
- [Leakage through random concepts grows with concept count, and soft representations always outperform hard ones on the downstream task](random-concepts-leakage-grows-with-count.md) — related
