---
type: claim
title: Hybrid hard negative sampling with response flip and interaction replace strategies supports TransKT performance
description: Hybrid hard negative sampling with response flip and interaction replace strategies supports TransKT performance
id: hybrid-hard-negative-sampling-contribution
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
    kind: causal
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

# Hybrid hard negative sampling with response flip and interaction replace strategies supports TransKT performance

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` An ablation on the Java&Python dataset compared variants with and without the response flip and interaction replace strategies to demonstrate the effectiveness of the hybrid hard negative sampling. [→ Han et al. 2025](#han-et-al-2025)
`q2 i?` The interaction replace strategy is motivated by the observed trend that learners correct on advanced concept questions also perform well on basic concept questions, while the reverse does not always hold. [→ Han et al. 2025 (2)](#han-et-al-2025-2)

## Evidence

### Han et al. 2025

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `causal · r2`

Ablation study on the Java&Python dataset (Table 4) evaluates the hybrid hard negative sampling module, with variants removing the response flip strategy, the interaction replace strategy, or both. The article states this was done "to demonstrate the effectiveness of the proposed hybrid hard negative sampling".

> "To demonstrate the effectiveness of the proposed hybrid hard negative sampling, we conducted further abla- tion study on Java&Python dataset."

### Han et al. 2025 (2)

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `design · r2`

Dataset observation motivating the interaction replace strategy: in the constructed dataset, "learners who are able to correctly answer questions involving advanced concepts generally also perform well on questions related to basic concepts", while the article notes the reverse does not always hold.

> "In our constructed dataset, we observe a notable trend: learners who are able to correctly answer questions involving advanced concepts generally also perform well on questions related to basic concepts."

## Discussion


## Related Claims
- [Benefits of the cross-course contrastive objective grow with the length of the learning history](contrastive-objective-benefit-grows-with-history-length.md) — related
- [Ablations show every TransKT component contributes, with the cross-course concept graph the most critical](transkt-ablation-component-contributions.md) — related
- [TransKT consistently outperforms state-of-the-art KT baselines across three cross-course datasets](transkt-outperforms-kt-baselines-cross-course.md) — related
- [TransKT performance depends on the regularization factor λ and graph convolution depth, with shallow GCNs preferred](transkt-hyperparameter-sensitivity-lambda-gcn-depth.md) — related
