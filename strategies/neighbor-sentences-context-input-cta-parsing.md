---
type: strategy
id: neighbor-sentences-context-input-cta-parsing
title: Include neighbor sentences in the model input to capture long-range context when extracting sentence relations
description: "To handle long-range context in conversational text, the article includes neighboring sentences in the model input: \"To model long-range context information for extracting sentence relations, neighbor sentences are in..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: junyi-du-2019
    resource: "https://doi.org/10.18653/v1/P19-1420"
    title: "Junyi Du, He Jiang, Jiaming Shen, and Xiang Ren. 2019. Eliciting Knowledge from Experts: Automatic Transcript Parsing for Cognitive Task Analysis. Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics. https://doi.org/10.18653/v1/P19-1420"
    author: Junyi Du, He Jiang, Jiaming Shen, and Xiang Ren
---

# Include neighbor sentences in the model input to capture long-range context when extracting sentence relations

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
To handle long-range context in conversational text, the article includes neighboring sentences in the model input: "To model long-range context information for extracting sentence relations, neighbor sentences are involved as a part of input." Different types of models for capturing context dependency are then applied over this augmented input, targeting extraction of relations between sentence spans.

## Design Implications

### Context
#### Requirements
- Neighbor sentences surrounding the target sentences must be included as part of the model input
#### Constraints
- 

### Target Learners
- Practitioners parsing conversational expert-interview text for knowledge elicitation

### Target Learning Goals
- Extracting relations between sentences in long conversational transcripts

### Affordances
- Weakly Supervised Cta Transcript Parsing Framework

## Claims

- [Automated CTA transcript parsing requires understanding long-range context in conversational text, and its labeled data is limited and indirect](../claims/cta-parsing-long-range-context-low-resource-challenges.md) [+W]

## Related Strategies
- Cta Parsing Two Task Decomposition Distant Supervision

## Examples
-

## Key Sources
- Junyi Du, He Jiang, Jiaming Shen, and Xiang Ren. 2019. Eliciting Knowledge from Experts: Automatic Transcript Parsing for Cognitive Task Analysis. Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics. https://doi.org/10.18653/v1/P19-1420
