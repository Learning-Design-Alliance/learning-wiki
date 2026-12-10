---
type: claim
title: Leakage through random concepts grows with concept count, and soft representations always outperform hard ones on the downstream task
description: Leakage through random concepts grows with concept count, and soft representations always outperform hard ones on the downstream task
id: random-concepts-leakage-grows-with-count
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2021
sources:
  - id: mahinpei-2021
    resource: "https://arxiv.org/abs/2106.13314"
    title: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314"
    author: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: mahinpei-2021-2
    resource: "https://arxiv.org/abs/2106.13314"
    title: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314"
    author: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Leakage through random concepts grows with concept count, and soft representations always outperform hard ones on the downstream task

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` As more random concepts are added, the predictiveness of hard concept representations increases, indicating even hard representations encode more information than intended. [→ Mahinpei 2021](#mahinpei-2021)
`q2 i?` Soft representations of random concepts consistently outperform hard representations of the same concepts on the downstream parity task. [→ Mahinpei 2021 (2)](#mahinpei-2021-2)

## Evidence

### Mahinpei 2021

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Appendix C simulation on MNIST parity using random hyperplane concepts (digits 0, 1, 6, 7; 10 seeds): "the predictiveness of the hard con- cept representations increases" with concept count, showing even hard representations encode more than intended.

> "As more ran- dom concepts are added, the predictiveness of the hard con- cept representations increases, notably indicating that even hard concepts representations can encode more informa- tion than we intend."

### Mahinpei 2021 (2)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Same Appendix C experiment: as random concepts accumulate, "these soft representations always perform better than the hard representations" on the downstream parity task.

> "The predictiveness of the soft concept representations increases even more so – these soft representations always perform better than the hard representations when used in the downstream task."

## Discussion


## Related Claims
- [Soft concept representations leak task-relevant information even when the CLM is trained sequentially (task-blind)](clm-sequential-training-soft-concept-leakage.md) — related
- [Bottleneck dimensions are impure: aligned dimensions predict non-aligned concepts (AUC greater than 0.6), incomplete concept sets worsen leakage, and added latent dimensions fail to align](concept-entanglement-bottleneck-dimensions.md) — related
- [Joint training with an incomplete concept set (M2) yields downstream AUC 0.999 versus 0.875 for a standard network using ground-truth hard labels](incomplete-concept-set-joint-training-auc.md) — related
