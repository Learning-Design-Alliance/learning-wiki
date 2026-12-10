---
type: claim
title: Expert human evaluators judge most INSTRUCTKG nodes and triplets correct, with substantial inter-annotator agreement
description: Expert human evaluators judge most INSTRUCTKG nodes and triplets correct, with substantial inter-annotator agreement
id: instructkg-human-evaluation-node-triplet-accuracy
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
  - id: alrabah-et-al-2026-2
    resource: "https://arxiv.org/abs/2602.17111"
    title: "Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111"
    author: Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Expert human evaluators judge most INSTRUCTKG nodes and triplets correct, with substantial inter-annotator agreement

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Inter-annotator agreement was substantial for both nodes and triplets (weighted kappa = 0.72 each) in the NLP reliability check. [→ AlRabah et al. 2026](#alrabah-et-al-2026)
`q2 i?` The LLM judge reaches F1 0.711 on 41,921 human-labeled LectureBank pairs, within the 0.68 to 0.74 range of supervised methods trained on those labels. [→ AlRabah et al. 2026 (2)](#alrabah-et-al-2026-2)

## Evidence

### AlRabah et al. 2026

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Reliability check: two annotators independently evaluated 20 sampled nodes and 20 triplets for the NLP course, with "weighted κ = 0.72" for both nodes and triplets.

> "Inter-annotator agreement was substantial for both nodes (weighted κ = 0.72, 85% exact agreement) and triplets (weighted κ = 0.72, 90% exact agreement)"

### AlRabah et al. 2026 (2)

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

External validation of the LLM judge against 41,921 human-labeled LectureBank prerequisite pairs. The judge "reaches F1 0.711, within the 0.68 to 0.74 range of supervised methods trained on those labels".

> "As an external check on 41,921 human labeled LectureBank pairs, the judge reaches F1 0.711, within the 0.68 to 0.74 range of supervised methods trained on those labels (Li et al., 2019)."

## Discussion


## Related Claims
- [Inter-annotator agreement was moderate (combined mean Fleiss's κ of 0.62 across 23 groups), yet most students reported having reached consensus](moderate-kappa-versus-perceived-consensus-gap.md) — related
- [Machine learning detects five of eight reflective-writing categories with substantial or almost perfect reliability and three with moderate reliability (Cohen's κ .53–.85)](ml-detects-reflection-categories-kappa-053-085.md) — related
- [Zero-shot INSTRUCTKG surpasses the training-free baseline on the MOOC prerequisite benchmark but stays below supervised classifiers](instructkg-zero-shot-mooc-prerequisite-benchmark.md) — related
