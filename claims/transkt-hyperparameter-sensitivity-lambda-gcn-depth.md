---
type: claim
title: TransKT performance depends on the regularization factor λ and graph convolution depth, with shallow GCNs preferred
description: TransKT performance depends on the regularization factor λ and graph convolution depth, with shallow GCNs preferred
id: transkt-hyperparameter-sensitivity-lambda-gcn-depth
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: han-et-al-2025
    resource: "https://arxiv.org/abs/2505.13489"
    title: "Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489"
    author: Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: han-et-al-2025-2
    resource: "https://arxiv.org/abs/2505.13489"
    title: "Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489"
    author: Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# TransKT performance depends on the regularization factor λ and graph convolution depth, with shallow GCNs preferred

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On the C&DS dataset, TransKT shows improvement with λ values between 0.4 and 0.8 compared with the no-contrastive configuration λ=1.0. [→ Han et al. 2025](#han-et-al-2025)
`q2 i?` Graph convolution depths L={1, 2} are recommended after deeper configurations showed degraded performance, which the authors attribute to over-smoothing. [→ Han et al. 2025 (2)](#han-et-al-2025-2)

## Evidence

### Han et al. 2025

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `design · r2`

Hyperparameter experiments on the C&DS dataset (Figure 9a,b) vary the regularization factor λ balancing prediction and contrastive losses; ACC and AUC improve for "λ values between 0.4 and 0.8" relative to λ=1.0.

> "Our TransKT model demonstrates varying levels of improvement with λ values between 0.4 and 0.8, compared to configurations without the cross-course contrastive objective (λ=1.0)."

### Han et al. 2025 (2)

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `design · r2`

Hyperparameter experiments on the C&DS dataset (Figure 9c,d) vary graph convolution network depth L, where L=0 means no semantic-enhanced knowledge propagation; the authors attribute degraded performance at greater depth to over-smoothing and recommend "selecting a smaller number of layers, specifically L={1, 2}".

> "We attribute this decrease in model performance to over-smoothing caused by increasing the depth of graph convolutional networks. Therefore, we recommend selecting a smaller number of layers, specifically L={1, 2}."

## Discussion


## Related Claims
- [Hybrid hard negative sampling with response flip and interaction replace strategies supports TransKT performance](hybrid-hard-negative-sampling-contribution.md) — related
- [TransKT consistently outperforms state-of-the-art KT baselines across three cross-course datasets](transkt-outperforms-kt-baselines-cross-course.md) — a broader claim this one bears on
- [Ablations show every TransKT component contributes, with the cross-course concept graph the most critical](transkt-ablation-component-contributions.md) — a broader claim this one bears on
- [Single-layer sequence encoders with 768-dimensional embeddings consistently achieved the best probe performance; added transformer depth degraded results](single-layer-768-dim-encoder-best.md) — related
- [Significant variance exists within and between GCN training runs for individual course instances, attributed to a floor effect from low user counts](gcn-variance-floor-effect-individual-instances.md) — related
