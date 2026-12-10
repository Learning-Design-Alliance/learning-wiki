---
type: claim
title: "Expert evaluation rates Graphusion's concept entity extraction higher than relation recognition, with GPT-4o best on both"
description: "Expert evaluation rates Graphusion's concept entity extraction higher than relation recognition, with GPT-4o best on both"
id: graphusion-expert-eval-relation-harder
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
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

# Expert evaluation rates Graphusion's concept entity extraction higher than relation recognition, with GPT-4o best on both

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Human expert ratings of Graphusion's knowledge graph construction output are higher for concept entity quality than for relation quality, and GPT-4o achieves the best rating on both. [→ Yang et al. 2024](#yang-et-al-2024)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794

`q2 · i?` · `design · r2`

Two domain experts rated Graphusion outputs from four LLMs on concept entity quality and relation quality with inter-annotator agreement. The article reports ratings for concept entity "surpasses relation" and that "GPT-4o achieves the best on both concept and relation".

> "Overall, the rating for concept entity surpasses relation, demonstrating the challenging of relation extraction. Among all, GPT-4o achieves the best on both concept and relation."

## Discussion


## Related Claims
- [Removing the fusion module significantly diminishes relation quality, with full Graphusion achieving the best ablation rating](fusion-module-ablation-relation-quality.md) — related
- [Expert evaluation finds larger, more capable LLM backbones produce higher-quality multi-domain graphs, with GPT-5 pro rated best](llm-backbone-graph-quality-expert-evaluation.md) — related
- [Without KG enhancement, GPT-4o generates more concept entities in TutorQA Task 2 and Task 3 responses, many irrelevant or broad](zero-shot-generates-more-concept-entities.md) — related
