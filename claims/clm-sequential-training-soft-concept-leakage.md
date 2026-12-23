---
type: claim
title: Soft concept representations leak task-relevant information even when the CLM is trained sequentially (task-blind)
description: Soft concept representations leak task-relevant information even when the CLM is trained sequentially (task-blind)
id: clm-sequential-training-soft-concept-leakage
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

# Soft concept representations leak task-relevant information even when the CLM is trained sequentially (task-blind)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly
> **Design limits** · Mahinpei 2021: no comparison group · Mahinpei 2021 (2): no comparison group · Mahinpei 2021 (3): no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` Soft concept representations of sequentially trained CLMs encode much more information than the concepts themselves, even when the concepts are irrelevant for the downstream task. [→ Mahinpei 2021](#mahinpei-2021)
`q2 i?` On an MNIST parity task with zero instances of the concepts (fours and fives), a sequentially trained concept-to-task model reached 69% test accuracy versus the 50% expected by chance. [→ Mahinpei 2021 (2)](#mahinpei-2021-2)
`q2 i?` Soft concept activations for 'is 4' preserve the first PCA dimension of the MNIST data (Pearson correlation of -0.72). [→ Mahinpei 2021 (3)](#mahinpei-2021-3)

## Evidence

### Mahinpei 2021

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Section 3 statement of the demonstration: CLMs trained separately from the concept-to-task model, i.e. task-blind, "nonetheless encode much more information than the concepts themselves" even when the concepts are task-irrelevant.

> "We show that, surprisingly, the soft concept representations of these CLMs nonetheless encode much more information than the concepts themselves, even when the concepts are irrelevant for the downstream task."

### Mahinpei 2021 (2)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Numerical MNIST experiment: a feedforward CLM and a concept-to-task network were trained sequentially on a parity task containing zero fours or fives, making the concepts task-irrelevant; the downstream model reached a "test accuracy of 69%" versus the 50% expected.

> "The latter model achieves a test accuracy of 69%, far higher than the expected 50%!"

### Mahinpei 2021 (3)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Figure 1 analysis of the same MNIST subset: the 'is 4' concept activations preserve observations' ordering along the first PCA dimension with a "Pearson correlation of -0.72".

> "Note that the "is 4" concept preserves the ordering of the colors, and thus encoding the first PCA dimension (Pearson correlation of -0.72)."

## Discussion


## Related Claims
- [Leakage through random concepts grows with concept count, and soft representations always outperform hard ones on the downstream task](random-concepts-leakage-grows-with-count.md) — related
- [In a synthetic three-concept task, a sequentially trained concept model reaches 95.9% downstream accuracy versus 74.5% from true concept labels, and its performance depends on activation choices](synthetic-sequential-concept-model-accuracy-gap.md) — related
