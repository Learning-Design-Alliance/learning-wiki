---
type: design
id: dialog-trees-as-rails-goal-aligned-llm-exploration
title: "Dialog trees as rails: balancing free exploration with concrete learning goals in LLM-supported dialogic learning"
description: The article proposes positioning dialog systems on a continuum of constraint and combining pre-written dialog trees with open-ended LLM queries.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: steve-oney-2024
    resource: "https://arxiv.org/abs/2411.10687"
    title: "Steve Oney, Yue Shen, Fei Wu, Young Suh Hong, Ziang Wang, Yamini Khajekar, Jiacheng Zhang, and April Yi Wang. (2024). EDBooks: AI-Enhanced Interactive Narratives for Programming Education. https://arxiv.org/abs/2411.10687"
    author: Steve Oney, Yue Shen, Fei Wu, Young Suh Hong, Ziang Wang, Yamini Khajekar, Jiacheng Zhang, and April Yi Wang
---

# Dialog trees as rails: balancing free exploration with concrete learning goals in LLM-supported dialogic learning

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes positioning dialog systems on a continuum of constraint and combining pre-written dialog trees with open-ended LLM queries. The trees guarantee accurate, goal-aligned content while LLM queries permit personalized exploration: "the dialog trees act as 'rails' to keep learners on track, but students can go 'off-road' by asking their own questions". Learning goals are represented by a target leaf node, and the reader UI highlights divergence from the target path with a link back to the main thread.

## Design Implications

### Context
#### Requirements
- Any content related to the learning goals must be accurate, so core content should be written or verified by authors
- Dialog representations with large state spaces or unpredictable open-ended generation are inappropriate when authors must verify learning material
#### Constraints
- The authors note that future advances in LLM accuracy, alignment, and goal planning might enable less constrained systems in the future

### Target Learners
- programming learners in self-directed or course-based settings

### Learning Goals
- building conceptual understanding of programming topics through dialogic learning

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **On the rails** (guides): no wiki element named. Progresses through the pre-written dialog tree toward the target leaf node that represents the learning goal.
2. **Off-road questions** (explores): [Question Formulation](../elements/question-formulation.md). Asks their own questions through open-ended LLM queries for personalized exploration beyond the tree.
3. **Back to the main thread** (redirects): no wiki element named. Follows the UI's link back to the main thread when divergence from the target path is highlighted.

## Related Designs
- 

## Examples
-

## Key Sources
- Steve Oney, Yue Shen, Fei Wu, Young Suh Hong, Ziang Wang, Yamini Khajekar, Jiacheng Zhang, and April Yi Wang. (2024). EDBooks: AI-Enhanced Interactive Narratives for Programming Education. https://arxiv.org/abs/2411.10687
