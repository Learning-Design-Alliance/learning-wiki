---
type: claim
title: "In a synthetic three-concept task, a sequentially trained concept model reaches 95.9% downstream accuracy versus 74.5% from true concept labels, and its performance depends on activation choices"
description: "In a synthetic three-concept task, a sequentially trained concept model reaches 95.9% downstream accuracy versus 74.5% from true concept labels, and its performance depends on activation choices"
id: synthetic-sequential-concept-model-accuracy-gap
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
    rigour: 1
  - id: mahinpei-2021-3
    resource: "https://arxiv.org/abs/2106.13314"
    title: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314"
    author: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: mahinpei-2021-4
    resource: "https://arxiv.org/abs/2106.13314"
    title: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314"
    author: "Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W."
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# In a synthetic three-concept task, a sequentially trained concept model reaches 95.9% downstream accuracy versus 74.5% from true concept labels, and its performance depends on activation choices

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (4 entries) · causal `r1`–`r2` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Mahinpei 2021: no comparison group · Mahinpei 2021 (4): no comparison group (read from the study by two models, 2026-12-10)

## Subclaims
`q2 i?` A model trained on the true concept labels achieves 74.5% accuracy, significantly better than the 60% expected from random guessing, so the concepts are not independent of the task. [→ Mahinpei 2021](#mahinpei-2021)
`q2 i?` The sequentially trained concept model achieves 95.9% accuracy on the downstream task, which the article notes is significantly higher than the concept-label model's performance. [→ Mahinpei 2021 (2)](#mahinpei-2021-2)
`q2 i?` Using sigmoid output activations instead of linear ones drops downstream task performance to 89.5%, making performance dependent on architectural choices. [→ Mahinpei 2021 (3)](#mahinpei-2021-3)
`q2 i?` A model trained directly on the features achieves 99.3% test accuracy, and the authors interpret g(x) as essentially a mild transformation of the features. [→ Mahinpei 2021 (4)](#mahinpei-2021-4)

## Evidence

### Mahinpei 2021

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Appendix B synthetic binary classification task with two features and three mutually exclusive binary concepts: a model predicting the task from the raw concept labels "achieves an accuracy of 74.5% on a test set", significantly better than the 60% expected of random guessing.

> "which achieves an accuracy of 74.5% on a test set. This is significantly better than the 60% we would expect of random guessing, so the concepts are not independent of the task."

### Mahinpei 2021 (2)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r1`

Same Appendix B experiment: training the second component on the CLM's concept predictions to convergence "achieves an accuracy of 95.9% on the downstream task", which the article calls surprising relative to the concept-label model's performance.

> "If we train the second component of our concept model to convergence, it achieves an accuracy of 95.9% on the downstream task."

### Mahinpei 2021 (3)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r2`

Same Appendix B experiment with sigmoid output activations in the features-to-concepts model: "the feature data is transformed in a more extreme way which results in task performance dropping to 89.5%", showing downstream performance depends on architectural choices.

> "If we instead use sigmoid activations to ensure our concept predictions lie between 0 and 1 (see Figure 7), the feature data is transformed in a more extreme way which results in task performance dropping to 89.5%."

### Mahinpei 2021 (4)

Mahinpei, A., Clark, J., Lage, I., Doshi-Velez, F., & Pan, W. (2021). Promises and Pitfalls of Black-Box Concept Learning Models. Proceedings of the 38th International Conference on Machine Learning, PMLR 139. https://arxiv.org/abs/2106.13314

`q2 · i?` · `causal · r1`

Same experiment, features-only baseline: a model predicting the task directly from features achieves "a test accuracy of 99.3%"; the authors interpret g(x) as "essentially a mild transformation of the features that resulted in a slightly harder task".

> "If we train a model to predict the task labels from the features directly, with no concepts (h(x) → ˆy), we achieve a test accuracy of 99.3% (Figure 6)."

## Discussion


## Related Claims
- [Soft concept representations leak task-relevant information even when the CLM is trained sequentially (task-blind)](clm-sequential-training-soft-concept-leakage.md) — related
- [Joint training with an incomplete concept set (M2) yields downstream AUC 0.999 versus 0.875 for a standard network using ground-truth hard labels](incomplete-concept-set-joint-training-auc.md) — related
