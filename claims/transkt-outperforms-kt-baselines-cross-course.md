---
type: claim
title: TransKT consistently outperforms state-of-the-art KT baselines across three cross-course datasets
description: TransKT consistently outperforms state-of-the-art KT baselines across three cross-course datasets
id: transkt-outperforms-kt-baselines-cross-course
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
---

# TransKT consistently outperforms state-of-the-art KT baselines across three cross-course datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across the Java&Python, C&DS and CS&MA datasets, TransKT achieves an average increase of 1.51% in ACC and 3.17% in AUC over the best baseline model. [→ Han et al. 2025](#han-et-al-2025)

## Evidence

### Han et al. 2025

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `design · r2`

Numerical comparison (Table 2) of TransKT against baseline KT models on three CCKT datasets derived from the PTADisc dataset, with baselines jointly trained on merged cross-course learning records. TransKT achieves an "average increase of 1.51% and 3.17% over the best baseline model in ACC and AUC, respectively."

> "Specifically, it achieves an average increase of 1.51% and 3.17% over the best baseline model in ACC and AUC, respectively."

## Discussion


## Related Claims
- [Hybrid hard negative sampling with response flip and interaction replace strategies supports TransKT performance](hybrid-hard-negative-sampling-contribution.md) — related
- [Integrating the cross-course concept graph and semantic-enhanced knowledge transfer module improves baseline KT models](semantic-enhanced-transfer-improves-baselines.md) — related
- [TransKT performance depends on the regularization factor λ and graph convolution depth, with shallow GCNs preferred](transkt-hyperparameter-sensitivity-lambda-gcn-depth.md) — a narrower finding that bears on this claim
