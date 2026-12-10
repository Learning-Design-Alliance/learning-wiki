---
type: claim
title: Removing the fusion module significantly diminishes relation quality, with full Graphusion achieving the best ablation rating
description: Removing the fusion module significantly diminishes relation quality, with full Graphusion achieving the best ablation rating
id: fusion-module-ablation-relation-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: yang-et-al-2024
    resource: "https://arxiv.org/abs/2407.10794"
    title: "Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794"
    author: Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Removing the fusion module significantly diminishes relation quality, with full Graphusion achieving the best ablation rating

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` In the module ablation, full Graphusion achieves the best average human rating of relation quality, while removing the fusion component significantly diminishes performance. [→ Yang et al. 2024](#yang-et-al-2024)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794

`q2 · i?` · `design · r2`

Ablation comparing LP, LPRAG, Extraction without fusion, and full Graphusion, rated by average human evaluation of relation quality. The article reports Graphusion "achieves the best performance" while removing the fusion component significantly diminishes performance.

> "Our findings in- dicate that the Graphusion framework achieves the best performance. Removing the core fusion com- ponent (the Extraction setting) significantly dimin- ishes performance, underscoring the effectiveness of the fusion module."

## Discussion


## Related Claims
- [Expert evaluation rates Graphusion's concept entity extraction higher than relation recognition, with GPT-4o best on both](graphusion-expert-eval-relation-harder.md) — related
