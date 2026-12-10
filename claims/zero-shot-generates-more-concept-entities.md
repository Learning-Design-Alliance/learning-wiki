---
type: claim
title: Without KG enhancement, GPT-4o generates more concept entities in TutorQA Task 2 and Task 3 responses, many irrelevant or broad
description: Without KG enhancement, GPT-4o generates more concept entities in TutorQA Task 2 and Task 3 responses, many irrelevant or broad
id: zero-shot-generates-more-concept-entities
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

# Without KG enhancement, GPT-4o generates more concept entities in TutorQA Task 2 and Task 3 responses, many irrelevant or broad

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Zero-shot GPT-4o generates more concept entities than the Graphusion-enhanced framework in Task 2 and Task 3 responses, and many of the extra entities are irrelevant or broad. [→ Yang et al. 2024](#yang-et-al-2024)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Graphusion: Leveraging Large Language Models for Scientific Knowledge Graph Fusion and Construction in NLP Education. https://arxiv.org/abs/2407.10794

`q2 · i?` · `design · r2`

Figure 7 comparison of concept entities generated in Task 2 and Task 3 responses by zero-shot GPT-4o versus the Graphusion framework. Without KG enhancement GPT-4o generated 11.04 and 11.54 entities, "many of which are irrelevant or broad".

> "The results show that with- out the enhancement of KG, GPT-4o tends to gen- erate more concept entities (Task 2: 11.04, Task 3: 11.54), many of which are irrelevant or broad."

## Discussion


## Related Claims
- [Integrating the concept graph into LLM question answering yields consistent performance enhancement, especially on Task 1.](cgllm-concept-graph-integration-improves-tutorqa-performance.md) — related
- [CGLLM leads to a consistent increase in concept identification in TutorQA Task 4, with GPT4 improving from 5.24 to 19.92 concepts.](cgllm-increases-concept-counts-task4.md) — related
- [Adding a constructed concept graph to GPT-4o significantly improves performance across TutorQA Tasks 1 to 5](kg-enhanced-pipeline-improves-tutorqa.md) — related
- [Expert evaluation rates Graphusion's concept entity extraction higher than relation recognition, with GPT-4o best on both](graphusion-expert-eval-relation-harder.md) — related
