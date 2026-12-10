---
type: strategy
id: transkt-hyperparameter-configuration-strategy
title: "Configure TransKT with moderate regularization (λ=0.7) and shallow graph convolution depth (L={1, 2})"
description: "For deployed TransKT systems, the article recommends a moderate regularization factor and shallow graph convolution: λ=0.7 as \"a reasonable balance between model performance and efficiency\", and \"selecting a smaller n..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: wenkang-han-2025
    resource: "https://arxiv.org/abs/2505.13489"
    title: "Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489"
    author: Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen
---

# Configure TransKT with moderate regularization (λ=0.7) and shallow graph convolution depth (L={1, 2})

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
For deployed TransKT systems, the article recommends a moderate regularization factor and shallow graph convolution: λ=0.7 as "a reasonable balance between model performance and efficiency", and "selecting a smaller number of layers, specifically L={1, 2}" to avoid over-smoothing. Both settings come from hyperparameter experiments on the C&DS dataset.

## Design Implications

### Context
#### Requirements
- Hyperparameter search over λ in the range 0.1 to 0.9 with step size 0.1 and over GCN depth L
#### Constraints
- Recommendations are based on experiments on the C&DS dataset only

### Target Learners
- learners whose knowledge is traced by deployed TransKT systems

### Target Learning Goals
- accurate prediction of learners' future performance

### Affordances
- [Transkt Contrastive Cross Course Model](../theories/deep-learning-knowledge-tracing-models.md)

## Claims

- [TransKT performance depends on the regularization factor λ and graph convolution depth, with shallow GCNs preferred](../claims/transkt-hyperparameter-sensitivity-lambda-gcn-depth.md) [+W]
- [Ablations show every TransKT component contributes, with the cross-course concept graph the most critical](../claims/transkt-ablation-component-contributions.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489
