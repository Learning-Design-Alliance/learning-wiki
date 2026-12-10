---
type: claim
title: Ablations show every TransKT component contributes, with the cross-course concept graph the most critical
description: Ablations show every TransKT component contributes, with the cross-course concept graph the most critical
id: transkt-ablation-component-contributions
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

# Ablations show every TransKT component contributes, with the cross-course concept graph the most critical

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Removing any module degrades performance across the three datasets, and removing semantic knowledge propagation (w/o.KP) causes the worst decline. [→ Han et al. 2025](#han-et-al-2025)
`q2 i?` Extracting semantic features directly without LLM explanation generation performs worse than using randomly initialized embedding features. [→ Han et al. 2025 (2)](#han-et-al-2025-2)

## Evidence

### Han et al. 2025

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `design · r2`

Ablation study (Figure 5) on the three CCKT datasets compares full TransKT with variants removing semantic knowledge propagation, semantic feature encoding, LLM explanation generation, or the contrastive objective. "w/o.KP performs the worst", which the authors link to uncovering cross-course behavioral correlations.

> "Among them, w/o.KP performs the worst, indicating that establish- ing a cross-course concept graph for knowledge transfer can effectively uncover the correlation between learners’ behav- iors across different courses."

### Han et al. 2025 (2)

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `design · r2`

In the same ablation, the w/o.LLM variant extracts semantic features from original question and concept text without LLM explanation generation; the article reports this "performs even worse than using randomly initialized embedding features."

> "In fact, extracting semantic features directly from the original content of questions and concepts performs even worse than using randomly initialized embedding features."

## Discussion


## Related Claims
- [Hybrid hard negative sampling with response flip and interaction replace strategies supports TransKT performance](hybrid-hard-negative-sampling-contribution.md) — related
- [Integrating the cross-course concept graph and semantic-enhanced knowledge transfer module improves baseline KT models](semantic-enhanced-transfer-improves-baselines.md) — related
- [TransKT performance depends on the regularization factor λ and graph convolution depth, with shallow GCNs preferred](transkt-hyperparameter-sensitivity-lambda-gcn-depth.md) — a narrower finding that bears on this claim
