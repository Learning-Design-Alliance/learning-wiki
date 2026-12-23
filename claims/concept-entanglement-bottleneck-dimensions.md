---
type: claim
title: "Bottleneck dimensions are impure: aligned dimensions predict non-aligned concepts (AUC greater than 0.6), incomplete concept sets worsen leakage, and added latent dimensions fail to align"
description: "Bottleneck dimensions are impure: aligned dimensions predict non-aligned concepts (AUC greater than 0.6), incomplete concept sets worsen leakage, and added latent dimensions fail to align"
id: concept-entanglement-bottleneck-dimensions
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
  - id: mahinpei-2021-2
    resource: "https://arxiv.org/abs/2106.13314"
    title: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314"
    author: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: mahinpei-2021-3
    resource: "https://arxiv.org/abs/2106.13314"
    title: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314"
    author: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Bottleneck dimensions are impure: aligned dimensions predict non-aligned concepts (AUC greater than 0.6), incomplete concept sets worsen leakage, and added latent dimensions fail to align

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly
> **Design limits** · Mahinpei 2021: no comparison group · Mahinpei 2021 (2): no comparison group · Mahinpei 2021 (3): no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` Aligned bottleneck dimensions also predict concepts they are not aligned with, with AUCs greater than 0.6, even when the complete concept set is supervised. [→ Mahinpei 2021](#mahinpei-2021)
`q2 i?` With an incomplete concept set (M2), both aligned dimensions predict the missing concept z+ with AUC of approximately 0.75. [→ Mahinpei 2021 (2)](#mahinpei-2021-2)
`q2 i?` The added unaligned bottleneck dimension in M3 does not consistently align with the missing concept across random trials (AUC 0.4 ± 0.4). [→ Mahinpei 2021 (3)](#mahinpei-2021-3)

## Evidence

### Mahinpei 2021

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Concept-purity analysis of jointly trained toy CBMs (Tables 1–3): every bottleneck dimension also predicts the concepts it is not aligned with, with "AUC's greater than 0.6", though pure dimensions would score around 0.5 since the concepts are independent by construction.

> "Although the aligned bottleneck dimensions are most predictive of the concepts with which they are aligned, they also have AUC's greater than 0.6 for concepts with which they are not aligned (Appendix Tables 1, 2, 3)."

### Mahinpei 2021 (2)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Same toy experiment, incomplete two-node CBM (M2): both aligned dimensions predict the missing concept z+ with "AUC of approximately 0.75", which the article reads as the model relaying missing-concept information through the bottleneck.

> "For M2, the concept dimensions aligned to x+ and y+ each predicts z+ with AUC of approximately 0.75."

### Mahinpei 2021 (3)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Same experiment, model M3 with one unaligned latent dimension: across random trials the added dimension "does not consistently align with the missing concept" (AUC 0.4 ± 0.4) and sometimes leaks information about x+ and y+.

> "We notice that the added bottleneck dimension in M3 does not consistently align with the missing concept across random trials (this dimension predicts z+ with an AUC of 0.4 ± 0.4)."

## Discussion


## Related Claims
- [Concept whitening (CW) does not prevent information leakage: any concept is predictable from any latent dimension with over 95% accuracy despite satisfied purity criteria](concept-whitening-does-not-prevent-leakage.md) — related
- [Joint training with an incomplete concept set (M2) yields downstream AUC 0.999 versus 0.875 for a standard network using ground-truth hard labels](incomplete-concept-set-joint-training-auc.md) — related
- [Leakage through random concepts grows with concept count, and soft representations always outperform hard ones on the downstream task](random-concepts-leakage-grows-with-count.md) — related
- [Humans predictably fall apart under time pressure on novel tasks, and many daily activities involve no inherent time pressure](time-pressure-novel-tasks-humans-fall-apart.md) — related
