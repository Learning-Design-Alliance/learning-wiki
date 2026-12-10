---
type: claim
title: INSTRUCTKG achieves higher triplet accuracy than the best baseline on Algorithms, NLP, and Database Systems
description: INSTRUCTKG achieves higher triplet accuracy than the best baseline on Algorithms, NLP, and Database Systems
id: instructkg-triplet-accuracy-beats-baseline
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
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
---

# INSTRUCTKG achieves higher triplet accuracy than the best baseline on Algorithms, NLP, and Database Systems

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` INSTRUCTKG with Qwen2.5-14B achieves triplet accuracy of 52% (Algorithms), 63% (NLP), and 61% (Database Systems), outperforming the best baseline KGGen-14B (41%, 48%, 43%) by 27-42 points. [→ AlRabah et al. 2026](#alrabah-et-al-2026)

## Evidence

### AlRabah et al. 2026

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Five-course LLM-judged comparison against KGGen and EDC (Table 2), same chunked lecture input. INSTRUCTKG with Qwen2.5-14B "achieves 52%, 63%, and 61% on Al- gorithms, NLP, and Database Systems", outperforming the best baseline KGGen-14B (41%, 48%, 43%) by 27%, 31%, and 42%.

> "For triplet accuracy, INSTRUCTKG with Qwen2.5-14B achieves 52%, 63%, and 61% on Al- gorithms, NLP, and Database Systems, outperform- ing the best baseline (KGGEN-14B: 41%, 48%, 43%) by 27%, 31%, and 42%."

## Discussion


## Related Claims
- [Clustering-based evidence aggregation, rather than role or temporal labels, drives INSTRUCTKG's triplet-accuracy advantage](clustering-drives-triplet-accuracy-advantage.md) — related
- [INSTRUCTKG performance improves with model size, with the largest gains between 8B and 14B](instructkg-performance-improves-with-model-size.md) — related
