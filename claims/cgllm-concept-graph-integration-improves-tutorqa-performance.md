---
type: claim
title: Integrating the concept graph into LLM question answering yields consistent performance enhancement, especially on Task 1.
description: Integrating the concept graph into LLM question answering yields consistent performance enhancement, especially on Task 1.
id: cgllm-concept-graph-integration-improves-tutorqa-performance
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
sources:
  - id: yang-et-al-2024
    resource: "https://arxiv.org/abs/2402.14293"
    title: "Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293"
    author: Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Integrating the concept graph into LLM question answering yields consistent performance enhancement, especially on Task 1.

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Across TutorQA Tasks 1-4, adding the concept graph via CGLLM consistently enhances QA performance for both GPT3.5 and GPT4, especially in Task 1. [→ Yang et al. 2024](#yang-et-al-2024)

## Evidence

### Yang et al. 2024

Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293

`q2 · i?` · `design · r2`

Comparison of GPT3.5 and GPT4 base models against the CGLLM framework on TutorQA Tasks 1-4 (Table 4) shows 'consistent performance enhancement with the integration of our concept graph, especially in Task 1', where Task 1 is a binary classification task evaluated with accuracy and F1.

> "The results show consistent performance enhancement with the integration of our concept graph, especially in Task 1. This supports our hypothesis that a knowledge-enhanced system possesses superior QA capabilities and can effectively handle a variety of situations."

## Discussion


## Related Claims
- [CGLLM leads to a consistent increase in concept identification in TutorQA Task 4, with GPT4 improving from 5.24 to 19.92 concepts.](cgllm-increases-concept-counts-task4.md) — related
- [Adding a constructed concept graph to GPT-4o significantly improves performance across TutorQA Tasks 1 to 5](kg-enhanced-pipeline-improves-tutorqa.md) — possibly the same claim (merge candidate)
- [Without KG enhancement, GPT-4o generates more concept entities in TutorQA Task 2 and Task 3 responses, many irrelevant or broad](zero-shot-generates-more-concept-entities.md) — related
