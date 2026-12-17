---
type: strategy
id: llm-assisted-outcome-alignment-mapping
title: Elicit an outcome tree from a domain expert, then generate outcome–item alignment mappings with an LLM and have the team verify them
description: "For non-formal e-learning systems that lack formulated outcomes, the article's procedure is to facilitate explicit outcome formulation by a domain expert starting from the system's highest-level goal, reusing existing..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
sources:
  - id: nursultan-askarbekuly-2025
    resource: "https://arxiv.org/abs/2509.18186"
    title: "Nursultan Askarbekuly, Timur Fayzrakhmanov, Sladjan Babarogi´c, Ivan Lukovi´c. (2025). An Outcome-Based Educational Recommender System. https://arxiv.org/abs/2509.18186"
    author: Nursultan Askarbekuly, Timur Fayzrakhmanov, Sladjan Babarogi´c, Ivan Lukovi´c
---

# Elicit an outcome tree from a domain expert, then generate outcome–item alignment mappings with an LLM and have the team verify them

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
For non-formal e-learning systems that lack formulated outcomes, the article's procedure is to facilitate explicit outcome formulation by a domain expert starting from the system's highest-level goal, reusing existing domain structures, then map outcomes to verifying items with a language model: 'we used an LLM to produce the initial alignments', with the mapping further checked and edited by the product team.

## Design Implications

### Context
#### Requirements
- A domain expert formulates the outcome tree, and the product team reviews and edits the LLM-generated mappings.
#### Constraints
- 

### Target Learners
- learners of non-formal e-learning systems without pre-existing outcome models

### Target Learning Goals
- coverage of every learning outcome by at least one verifying assessment item

## Claims

- [Subject-matter experts correctly labeled 400 of 570 learning-outcome pairs (70%), supporting the use of large language models in curriculum mapping.](../claims/expert-validation-70-percent-pairs.md) [+W]

## Related Patterns
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): carries out the whole pattern

## Related Strategies
- 

## Examples
-

## Key Sources
- Nursultan Askarbekuly, Timur Fayzrakhmanov, Sladjan Babarogi´c, Ivan Lukovi´c. (2025). An Outcome-Based Educational Recommender System. https://arxiv.org/abs/2509.18186
