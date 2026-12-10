---
type: claim
title: "CLLMRec significantly outperforms five baseline recommenders on two MOOC datasets across HR@1, NDCG@5 and MRR@5"
description: "CLLMRec significantly outperforms five baseline recommenders on two MOOC datasets across HR@1, NDCG@5 and MRR@5"
id: clllrec-outperforms-baselines-two-mooc-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: xiong-et-al-2025
    resource: "https://arxiv.org/abs/2511.17041"
    title: "Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041"
    author: Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: xiong-et-al-2025-2
    resource: "https://arxiv.org/abs/2511.17041"
    title: "Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041"
    author: Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# CLLMRec significantly outperforms five baseline recommenders on two MOOC datasets across HR@1, NDCG@5 and MRR@5

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On ASSIST09, CLLMRec achieves HR@1 of 0.6359 versus the best baseline GCARec at 0.2513, a 153% relative improvement. [→ Xiong et al. 2025](#xiong-et-al-2025)
`q2 i?` On ASSIST12, CLLMRec achieves HR@1 of 0.5365, outperforming BERT4Rec at 0.2540, with advantages reported consistent across datasets and metrics. [→ Xiong et al. 2025 (2)](#xiong-et-al-2025-2)

## Evidence

### Xiong et al. 2025

Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041

`q2 · i?` · `design · r2`

Performance comparison on the ASSIST09 MOOC dataset (Table 5) against five baselines including ACKRec, GCARec and BERT4Rec, averaged over five random seeds. CLLMRec achieved "a HR@1 of 0.6359, representing a 153% relative improvement over the best baseline (GCARec at 0.2513)".

> "On ASSIST09, CLLMRec achieves a HR@1 of 0.6359, representing a 153% relative improvement over the best baseline (GCARec at 0.2513)."

### Xiong et al. 2025 (2)

Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041

`q2 · i?` · `design · r2`

Same comparison on ASSIST12: CLLMRec reached "0.5365 HR@1 on ASSIST12, significantly outperforming BERT4Rec (0.2540)", with advantages reported consistent across both datasets and all three ranking metrics.

> "The performance advantages are consistent across datasets, with CLLMRec achieving 0.5365 HR@1 on ASSIST12, significantly outperforming BERT4Rec (0.2540)."

## Discussion


## Related Claims
- [Ablations show the distillation stage transfers prerequisite knowledge and DKT-based cognitive-state integration contributes to final ranking](clllrec-ablation-distillation-and-cognitive-state.md) — related
