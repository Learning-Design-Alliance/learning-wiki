---
type: claim
title: "INSTRUCTKG's triplet errors concentrate in edge direction and relation typing, and evidence-based filtering does not improve accuracy"
description: "INSTRUCTKG's triplet errors concentrate in edge direction and relation typing, and evidence-based filtering does not improve accuracy"
id: instructkg-errors-direction-typing-filtering-null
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

# INSTRUCTKG's triplet errors concentrate in edge direction and relation typing, and evidence-based filtering does not improve accuracy

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Of 1,591 triplets scored wrong or partial with Qwen2.5-14B, only 1% connect unrelated concepts; 49% are plausible but unsupported, 28% reverse the direction, and 22% assign the wrong relation type. [→ AlRabah et al. 2026](#alrabah-et-al-2026)

## Evidence

### AlRabah et al. 2026

Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111

`q2 · i?` · `design · r2`

Error analysis of the 1,591 triplets scored wrong or partial with Qwen2.5-14B. Errors concentrate in direction and typing: "28% reverse the direction, and 22% assign the wrong relation type", while only 1% connect unrelated concepts.

> "Only 1% connect unrelated concepts; 49% are plausible but unsupported by the retrieved evidence, 28% reverse the direction, and 22% assign the wrong relation type."

## Discussion


## Related Claims
- [Clustering-based evidence aggregation, rather than role or temporal labels, drives INSTRUCTKG's triplet-accuracy advantage](clustering-drives-triplet-accuracy-advantage.md) — related
