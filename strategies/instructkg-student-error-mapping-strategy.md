---
type: strategy
id: instructkg-student-error-mapping-strategy
title: Map student errors to prerequisite concept gaps via the constructed knowledge graph
description: "A downstream diagnostic that maps student errors to concept gaps using an INSTRUCTKG graph: questions are tagged to graph concepts via embedding-based candidate selection and LLM assignment, and errors are traced back..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: abdulrahman-alrabah-2026
    resource: "https://arxiv.org/abs/2602.17111"
    title: "Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111"
    author: Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini
---

# Map student errors to prerequisite concept gaps via the constructed knowledge graph

> **Strategy** · [All strategies](index.md)
> **Evidence** · 7 claims (5 for, 1 mixed, 1 against) · 2 studies (1 causal, 1 design), `q2` · 0 of 2 report an effect size · 7 claims rest on one study

## Description
A downstream diagnostic that maps student errors to concept gaps using an INSTRUCTKG graph: questions are tagged to graph concepts via embedding-based candidate selection and LLM assignment, and errors are traced back to tagged concepts. The article shows an incorrect WHERE clause can be "linked through the dependency structure to FROM CLAUSE, a prerequisite that may also need reinforcement".

## Design Implications

### Context
#### Requirements
- A constructed course knowledge graph with dependency edges, plus question-concept tagging via "embedding-based candidate selection and LLM concept assignment" and student submissions to compare against expected solutions.
#### Constraints
- Demonstrated on SQL problems from a real university course with synthetic student submissions, in the Database Systems domain.

### Target Learners
- Students in large-scale university courses
- Instructors of large-scale university courses

### Target Learning Goals
- Diagnosing foundational concept gaps underlying student errors
- Targeting remediation of prerequisite concepts

### Affordances
- [Instructkg Framework](../research-methods/instructkg.md)

## Claims

- [Expert human evaluators judge most INSTRUCTKG nodes and triplets correct, with substantial inter-annotator agreement](../claims/instructkg-human-evaluation-node-triplet-accuracy.md) [+W]
- [INSTRUCTKG achieves higher triplet accuracy than the best baseline on Algorithms, NLP, and Database Systems](../claims/instructkg-triplet-accuracy-beats-baseline.md) [+W]
- [Zero-shot INSTRUCTKG surpasses the training-free baseline on the MOOC prerequisite benchmark but stays below supervised classifiers](../claims/instructkg-zero-shot-mooc-prerequisite-benchmark.md) [+W]
- [Zero-shot GPT-4 and GPT-4o surpass the best supervised baseline on NLP prerequisite link prediction, and RAG yields further improvement](../claims/zero-shot-llm-link-prediction-beats-supervised.md) [+W]
- [INSTRUCTKG's triplet errors concentrate in edge direction and relation typing, and evidence-based filtering does not improve accuracy](../claims/instructkg-errors-direction-typing-filtering-null.md) [-W]
- [INSTRUCTKG performance improves with model size, with the largest gains between 8B and 14B](../claims/instructkg-performance-improves-with-model-size.md) [+W]
- [Clustering-based evidence aggregation, rather than role or temporal labels, drives INSTRUCTKG's triplet-accuracy advantage](../claims/clustering-drives-triplet-accuracy-advantage.md) [~W]

## Related Strategies

- [Diagnostic Assessment](diagnostic-assessment.md)

## Examples
-

## Key Sources
- Abdulrahman AlRabah, Priyanka Kargupta, Jiawei Han, Abdussalam Alawini. (2026). Instructor-Aligned Knowledge Graphs for Personalized Learning. arXiv preprint arXiv:2602.17111. https://arxiv.org/abs/2602.17111
