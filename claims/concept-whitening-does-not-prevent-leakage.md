---
type: claim
title: "Concept whitening (CW) does not prevent information leakage: any concept is predictable from any latent dimension with over 95% accuracy despite satisfied purity criteria"
description: "Concept whitening (CW) does not prevent information leakage: any concept is predictable from any latent dimension with over 95% accuracy despite satisfied purity criteria"
id: concept-whitening-does-not-prevent-leakage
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

# Concept whitening (CW) does not prevent information leakage: any concept is predictable from any latent dimension with over 95% accuracy despite satisfied purity criteria

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Mahinpei 2021: no comparison group · Mahinpei 2021 (2): no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` Despite satisfying all three purity criteria reported by Chen et al., a CW model's latent dimensions predict all three concepts with over 95% accuracy. [→ Mahinpei 2021](#mahinpei-2021)
`q2 i?` Interpreting CW model weights misleads: the first aligned dimension's weight (0.874) far exceeds the second's (0.056) although the two concepts are equally important for the task. [→ Mahinpei 2021 (2)](#mahinpei-2021-2)

## Evidence

### Mahinpei 2021

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Appendix E MNIST experiment (digits 1–6, classifying 'less than 4'): a purity-check network given single CW-layer dimensions predicts "any of the three concepts from any of the latent dimensions" with over 95% accuracy, despite high AUC scores from whitening.

> "We observe that the purity check model can predict any of the three concepts from any of the latent dimensions (aligned or not aligned with a concept) with over 95% accuracy."

### Mahinpei 2021 (2)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Same CW trial: final linear-layer weights on the two aligned dimensions are 0.874 and 0.056 although concepts c1 and c2 are "equally important for predicting the downstream task labels", so weight interpretation would wrongly rank c1 as more important than c2.

> "we examine the final linear layer's weights which are applied to the global average pooling values for each of the CW layer's dimensions and observe that the first weight is 0.874 while the second weight is 0.056."

## Discussion


## Related Claims
- [Bottleneck dimensions are impure: aligned dimensions predict non-aligned concepts (AUC greater than 0.6), incomplete concept sets worsen leakage, and added latent dimensions fail to align](concept-entanglement-bottleneck-dimensions.md) — related
