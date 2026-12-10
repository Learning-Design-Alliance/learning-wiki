---
type: strategy
id: refine-kc-prompts-inspect-no-learning-kcs
title: Refine KC extraction prompts and use the refined KC model to inspect expert-designed KCs that show no learning
description: "The authors' stated future work: \"refining the prompts to reduce the performance gap we observed between LLM-generated and expert-designed KC models\", and using the refined KC model to reveal insights into expert-desi..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: canwen-wang-2025
    resource: "https://arxiv.org/abs/2511.09935"
    title: "Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935"
    author: Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger
---

# Refine KC extraction prompts and use the refined KC model to inspect expert-designed KCs that show no learning

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (1 for, 2 mixed, 1 against) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The authors' stated future work: "refining the prompts to reduce the performance gap we observed between LLM-generated and expert-designed KC models", and using the refined KC model to reveal insights into expert-designed KCs that show no learning, in order to help improve instruction. It builds directly on the cosine-similarity merging evaluated in this study.

## Design Implications

### Context
#### Requirements
- Refined extraction prompts whose KC model closes the RMSE gap with the expert-designed LOs-new-MCQ model
#### Constraints
- The current simulated textbook prompts performed significantly worse than the expert-designed model (RMSE 0.4285 vs 0.4206)

### Target Learners
- master's-level E-learning course students

### Target Learning Goals
- improving instruction for knowledge components that show no learning

## Claims

- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](../claims/llm-simulated-textbook-kc-worse-than-expert-model.md) [-M]
- [LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC](../claims/llm-kc-labels-superfluous-wording.md) [~W]
- [Merging semantically similar LLM-generated KC labels at a cosine similarity threshold of 0.8 significantly improves RMSE over the vanilla simulated textbook approach](../claims/cosine-similarity-merging-improves-llm-kc-model.md) [+M]
- [KC merge threshold trades model size against fit: thresholds 0.9, 0.8, and 0.7 yield 511, 428, and 273 KCs with RMSE 0.4264, 0.4259, and 0.4270](../claims/kc-merge-threshold-rmse-tradeoff.md) [~M]

## Related Strategies

- [Incorporate an expert human in the loop to support LLM coding of difficult adjacent coding categories](expert-human-in-loop-for-llm-pck-coding.md)

## Examples
-

## Key Sources
- Canwen Wang, Jionghao Lin, and Kenneth R. Koedinger. (2025). Leveraging Large Language Models for Identifying Knowledge Components. https://arxiv.org/abs/2511.09935
