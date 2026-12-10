---
type: claim
title: "Clustering-based evidence aggregation, rather than role or temporal labels, drives INSTRUCTKG's triplet-accuracy advantage"
description: "Clustering-based evidence aggregation, rather than role or temporal labels, drives INSTRUCTKG's triplet-accuracy advantage"
id: clustering-drives-triplet-accuracy-advantage
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: alrabah-et-al-2026
    resource: "https://arxiv.org/abs/2602.17111"
    title: "Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111"
    author: Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: alrabah-et-al-2026-2
    resource: "https://arxiv.org/abs/2602.17111"
    title: "Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111"
    author: Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Clustering-based evidence aggregation, rather than role or temporal labels, drives INSTRUCTKG's triplet-accuracy advantage

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Clustering supplies roughly half of all candidate pairs and yields about twice as many correct edges at equal precision (466 vs. 236 on Finance). [→ AlRabah et al. 2026](#alrabah-et-al-2026)
`q2 i?` Role and temporal context contribute little direct per-edge accuracy on candidate pairs shared with the Context-only ablation (mean difference 0.004). [→ AlRabah et al. 2026 (2)](#alrabah-et-al-2026-2)

## Evidence

### AlRabah et al. 2026

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Ablation analysis on the five-course benchmark (Table 2). The article attributes the triplet advantage to clustering, which "supplies roughly half of all candidate pairs and yields about twice as many correct edges at equal precision (466 vs. 236 on Finance)".

> "The advantage comes instead from clustering, which supplies roughly half of all candidate pairs and yields about twice as many correct edges at equal precision (466 vs. 236 on Finance)."

### AlRabah et al. 2026 (2)

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Context-only ablation (Qwen2.5-14B) on shared candidate pairs. Per-edge accuracy is "essentially unchanged (mean difference 0.004)", indicating role and temporal labels add little direct accuracy at these scales.

> "on candidate pairs shared with it, per edge accuracy is essentially unchanged (mean difference 0.004), so role and temporal context contribute little direct accuracy at these scales."

## Discussion


## Related Claims
- [INSTRUCTKG achieves higher triplet accuracy than the best baseline on Algorithms, NLP, and Database Systems](instructkg-triplet-accuracy-beats-baseline.md) — related
- [INSTRUCTKG's triplet errors concentrate in edge direction and relation typing, and evidence-based filtering does not improve accuracy](instructkg-errors-direction-typing-filtering-null.md) — related
