---
type: claim
title: Benefits of the cross-course contrastive objective grow with the length of the learning history
description: Benefits of the cross-course contrastive objective grow with the length of the learning history
id: contrastive-objective-benefit-grows-with-history-length
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
sources:
  - id: han-et-al-2025
    resource: "https://arxiv.org/abs/2505.13489"
    title: "Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489"
    author: Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Benefits of the cross-course contrastive objective grow with the length of the learning history

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` On the Java&Python dataset, the AUC improvement from the cross-course contrastive objective increased with the truncated history-length upper limit, reaching 1.22% at an upper limit of 128. [→ Han et al. 2025](#han-et-al-2025)

## Evidence

### Han et al. 2025

Wenkang Han, Wang Lin, Liya Hu, Zhenlong Dai, Yiyun Zhou, Mengze Li, Zemin Liu, Chang Yao, Jingyuan Chen. (2025). Contrastive Cross-Course Knowledge Tracing via Concept Graph Guided Knowledge Transfer. arXiv. https://arxiv.org/abs/2505.13489

`q2 · i?` · `causal · r1`

Experiments on the Java&Python dataset truncated learner interaction records at several history-length upper limits, comparing models with and without the cross-course contrastive objective. The benefit "increased with the upper limit of learning history length, reaching a 1.22% improvement in AUC when the upper limit was set to 128."

> "As depicted in Figure 4, the benefits of the cross-course contrastive learning objective increased with the upper limit of learning history length, reaching a 1.22% improvement in AUC when the upper limit was set to 128."

## Discussion


## Related Claims
- [Extending maximum sequence length from 50 to 100 does not lead to consistent knowledge-tracing performance improvements; negative changes appear more frequently across models and datasets](longer-sequence-length-no-consistent-pkt-gain.md) — reports the opposite
- [Longer student histories do not improve LLM knowledge tracing: FKT AUC-ROC stays near 0.5-0.6 whether models see 50 or 400 prior interactions](context-length-no-effect-fkt.md) — reports the opposite
- [Hybrid hard negative sampling with response flip and interaction replace strategies supports TransKT performance](hybrid-hard-negative-sampling-contribution.md) — related
