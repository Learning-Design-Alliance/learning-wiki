---
type: claim
title: Ablations show the distillation stage transfers prerequisite knowledge and DKT-based cognitive-state integration contributes to final ranking
description: Ablations show the distillation stage transfers prerequisite knowledge and DKT-based cognitive-state integration contributes to final ranking
id: clllrec-ablation-distillation-and-cognitive-state
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-10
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

# Ablations show the distillation stage transfers prerequisite knowledge and DKT-based cognitive-state integration contributes to final ranking

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-10 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The Only-Ranker ablation reaches 0.9900 HR@1 on knowledge-distillation evaluation but 0.0320 HR@1 on preference-learning evaluation on ASSIST09, indicating the two training stages play distinct roles. [→ Xiong et al. 2025](#xiong-et-al-2025)
`q2 i?` Removing the DKT cognitive-state feature (w/o-DKT) causes significant performance degradation, indicating cognitive-state integration matters in the fine-ranking stage. [→ Xiong et al. 2025 (2)](#xiong-et-al-2025-2)

## Evidence

### Xiong et al. 2025

Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041

`q2 · i?` · `design · r2`

Ablation study (Table 6) on ASSIST09: the Only-Ranker variant showed "exceptional performance in knowledge distillation evaluation (0.9900 HR@1 on ASSIST09) but poor performance in preference learning evaluation (0.0320 HR@1)", which the authors read as confirming both stages contribute.

> "exceptional performance in knowledge distillation evaluation (0.9900 HR@1 on ASSIST09) but poor performance in preference learning evaluation (0.0320 HR@1)"

### Xiong et al. 2025 (2)

Xiangrui Xiong, Yichuan Lu, Zifei Pan, and Chang Sun (2025). CLLMRec: LLM-powered Cognitive-Aware Concept Recommendation via Semantic Alignment and Prerequisite Knowledge Distillation. arXiv preprint. https://arxiv.org/abs/2511.17041

`q2 · i?` · `design · r2`

Ablation on both datasets: removing the DKT cognitive-state feature from the fine-ranker produced "significant performance degradation", which the authors attribute to the importance of cognitive state integration in the fine-ranking stage.

> "The CLLMRec-w/o-DKT variant shows significant performance degradation, highlighting the importance of cognitive state integration in the fine-ranking stage."

## Discussion


## Related Claims
- [CLLMRec significantly outperforms five baseline recommenders on two MOOC datasets across HR@1, NDCG@5 and MRR@5](clllrec-outperforms-baselines-two-mooc-datasets.md) — related
