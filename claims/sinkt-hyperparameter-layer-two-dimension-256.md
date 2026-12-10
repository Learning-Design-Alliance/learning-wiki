---
type: claim
title: SINKT performs best with two graph encoder layers and a 256-dimensional representation
description: SINKT performs best with two graph encoder layers and a 256-dimensional representation
id: sinkt-hyperparameter-layer-two-dimension-256
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
sources:
  - id: fu-et-al-2024
    title: Fu et al. 2024
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: fu-et-al-2024-2
    title: Fu et al. 2024 (2)
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# SINKT performs best with two graph encoder layers and a 256-dimensional representation

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 design `r2` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Across four datasets, SINKT performs best in most cases with k = 2 graph encode layers, indicating second-order relationships are crucial. [→ Fu et al. 2024](#fu-et-al-2024)
`q3 i?` The best representation dimension is 256, larger than the 64 or 128 typical of transductive KT models. [→ Fu et al. 2024 (2)](#fu-et-al-2024-2)

## Evidence

### Fu et al. 2024

Lingyue Fu, Hao Guan, Kounianhua Du, Jianghao Lin, Wei Xia, Weinan Zhang, Ruiming Tang, Yasheng Wang, and Yong Yu. 2024. SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model. In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management (CIKM '24). https://doi.org/10.1145/3627673.3679760

`q3 · i?` · `design · r2`

Parameter sensitivity analysis (RQ4, Figure 6) varying graph encode layers k from 0 to 3 on four datasets. The article reports SINKT "performs best in most cases when k = 2", naming concept-question-concept, concept-concept-question and question-concept-question as primary second-order relationships.

> "We find that SINKT performs best in most cases when k = 2, which indicates that second-order relationships in the concept-question heterogeneous graph are crucial for the learning process."

### Fu et al. 2024 (2)

Lingyue Fu, Hao Guan, Kounianhua Du, Jianghao Lin, Wei Xia, Weinan Zhang, Ruiming Tang, Yasheng Wang, and Yong Yu. 2024. SINKT: A Structure-Aware Inductive Knowledge Tracing Model with Large Language Model. In Proceedings of the 33rd ACM International Conference on Information and Knowledge Management (CIKM '24). https://doi.org/10.1145/3627673.3679760

`q3 · i?` · `design · r2`

Sensitivity analysis (Figure 7) evaluating representation dimension d over 128, 256 and 512 on four datasets. The article suggests "the best representation dimension of SINKT is 256", and attributes the gap with transductive models' 64 or 128 to encoding extensive open-world knowledge.

> "We suggest that the best representation dimension of SINKT is 256. However, existing transductive KT models usually choose 64 or 128 as the representation dimension of concepts and questions."

## Discussion


## Related Claims
- [Ablations show textual initialization, GAT structural encoding, jumping knowledge, and the GPT-4 concept graph each contribute to SINKT's performance](sinkt-ablation-module-contributions.md) — related
- [Single-layer sequence encoders with 768-dimensional embeddings consistently achieved the best probe performance; added transformer depth degraded results](single-layer-768-dim-encoder-best.md) — related
- [SINKT significantly outperforms 12 existing transductive KT models across four real-world datasets on both accuracy and AUC](sinkt-outperforms-transductive-kt-baselines.md) — related
