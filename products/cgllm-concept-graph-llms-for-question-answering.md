---
type: product
id: cgllm-concept-graph-llms-for-question-answering
title: CGLLM (Concept Graph LLMs for Question Answering)
description: CGLLM is a LangChain-based pipeline developed by Rui Yang et al.
product_kind: software
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
---

# CGLLM (Concept Graph LLMs for Question Answering)

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
CGLLM is a LangChain-based pipeline developed by Rui Yang et al. that uses a concept graph and separate LLMs for graph querying and contextual answer generation in NLP education.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **CGLLM: a pipeline integrating concept graphs with LLMs for educational question answering**: CGLLM (Concept Graph LLMs for Question Answering) is a pipeline built on the Langchain framework that enhances the interaction between LLMs and the concept graph. It 'utilizes separate LLMs for command querying and answer generation': one LLM generates Cypher commands to retrieve concept paths from the graph, and those paths serve as contextual prompts for another LLM to perform concept graph reasoning and generate answers. (Rui Yang et al. (2024))

### Claims
- [Integrating the concept graph into LLM question answering yields consistent performance enhancement, especially on Task 1.](../claims/cgllm-concept-graph-integration-improves-tutorqa-performance.md) [+M]
- [CGLLM leads to a consistent increase in concept identification in TutorQA Task 4, with GPT4 improving from 5.24 to 19.92 concepts.](../claims/cgllm-increases-concept-counts-task4.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Rui Yang, Boming Yang, Sixun Ouyang, Tianwei She, Aosong Feng, Yuang Jiang, Freddy Lecue, Jinghui Lu, Irene Li. (2024). Leveraging Large Language Models for Concept Graph Recovery and Question Answering in NLP Education. https://arxiv.org/abs/2402.14293
