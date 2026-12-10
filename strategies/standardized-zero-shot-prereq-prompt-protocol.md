---
type: strategy
id: standardized-zero-shot-prereq-prompt-protocol
title: Standardized four-component zero-shot prompting protocol for eliciting comparable prerequisite lists across LLMs
description: To compare models fairly, every LLM is queried with the same prompt that casts it as an education expert and requests a comma-separated list of prerequisite concepts.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: ngoc-luyen-le-and-marie-hélène-abel-2025
    resource: "https://arxiv.org/abs/2507.18479"
    title: "Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479"
    author: Ngoc Luyen Le and Marie-Hélène Abel
---

# Standardized four-component zero-shot prompting protocol for eliciting comparable prerequisite lists across LLMs

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
To compare models fairly, every LLM is queried with the same prompt that casts it as an education expert and requests a comma-separated list of prerequisite concepts. Each model "receives a standardized instruction to act as an education expert and return a comma-separated list of prerequisite concepts without explanations or additional formatting". Outputs are then parsed and normalized through lowercasing, whitespace trimming, and punctuation removal to minimize surface-level formatting differences before scoring.

## Design Implications

### Context
#### Requirements
- The prompt must include context, instruction, input text with the skill name and description, and a formatting indicator.
- Responses must be parsed into list structures and normalized before lexical or semantic comparison.
#### Constraints
- The protocol restricts output to a comma-separated list with no explanations, reasoning steps, or commentary, which limits the reasoning the model may surface.

### Target Learners
- education technology developers evaluating LLMs
- researchers benchmarking prerequisite prediction

### Target Learning Goals
- generating comparable prerequisite skill lists across different language models

### Affordances
- Zero Shot Prereq Skill Prediction Task Formulation

## Claims

- [Divergence between BERTScore and semantic similarity suggests some LLMs rely on surface-level lexical matching rather than conceptual understanding of prerequisites](../claims/bertscore-semantic-similarity-divergence-llm-prereq.md) [~W]
- [LLaMA4-Maverick achieves the highest BERTScore F1 (0.8347) among 13 LLMs predicting prerequisite skills zero-shot against expert-defined ESCO ground truth](../claims/llama4-maverick-highest-f1-zero-shot-prereq.md) [+W]
- [Several strong prerequisite-predicting LLMs respond in under 2 seconds on average, and top performers combine high accuracy with low-to-moderate latency](../claims/llm-prereq-latency-under-two-seconds.md) [+W]
- [Modern LLMs can, to a significant extent, infer prerequisite skill relationships from skill names and descriptions alone in a zero-shot setting](../claims/llms-infer-prerequisite-relationships-zero-shot.md) [+W]

## Related Strategies

- Esco Prereqskill Benchmark Dataset
- [Query each LLM once per question in a new conversation thread with a standardized prompt template](standardized-single-query-llm-evaluation-protocol.md)
- [Translate deductive coding rubrics into structured zero-shot prompts to compare LLM coding against human coding](zero-shot-prompt-codebook-translation-strategy.md)

## Examples
-

## Key Sources
- Ngoc Luyen Le and Marie-Hélène Abel. (2025). How Well Do LLMs Predict Prerequisite Skills? Zero-Shot Comparison to Expert-Defined Concepts. arXiv:2507.18479 [cs.IR]. https://arxiv.org/abs/2507.18479
