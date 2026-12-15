---
type: design
id: deepseek-abstract-writing-platform-constrained-prompts
title: Custom GenAI writing platform with 30-word prompt limit and copy-paste disabled
description: The learning task used a custom-built platform integrated with the DeepSeek Large Language Model in which students wrote an academic abstract for a research paper.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: angxuan-chen-2026
    title: "Angxuan Chen, Jiyou Jia. (2026). Tracing GenAI Literacy: Uncovering Student-AI Interaction Patterns in Academic Writing through Epistemic Network Analysis. First International Workshop on Advancing AI Literacy with Learning Analytics (AI-LIT) @ LAK26, April 2026."
    author: Angxuan Chen, Jiyou Jia
---

# Custom GenAI writing platform with 30-word prompt limit and copy-paste disabled

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The learning task used a custom-built platform integrated with the DeepSeek Large Language Model in which students wrote an academic abstract for a research paper. To encourage meaningful interaction, "the platform imposed a 30-word limit per prompt and disabled copy-pasting, forcing students to synthesize AI outputs rather than passively adopting them." The full interaction log of timestamped prompts and AI responses served as the data source.

## Design Implications

### Context
#### Requirements
- Requires an integrated LLM writing environment that logs timestamped prompts and responses.
#### Constraints
- The 30-word limit and copy-paste ban constrain how findings generalize to unconstrained GenAI use.

### Target Learners
- university students (M age = 20.1)

### Learning Goals
- academic abstract writing with GenAI support

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Draft the abstract** (produce): [Generation](../elements/generation.md). Students write an academic abstract for a research paper on the custom LLM writing platform.
2. **Prompt the AI** (query): [Question Formulation](../elements/question-formulation.md). Students formulate their own prompts to the DeepSeek LLM within a 30-word cap.
3. **Synthesize AI output** (integrate): [Generative Processing](../elements/generative-processing.md). Students rework AI outputs into their own text because copy-pasting is disabled.

## Principles Applied
- [Design tools so productive usage is guaranteed by affordances and constraints rather than instructions](../principles/productive-usage-guaranteed-by-design.md)

## Related Designs

- [Custom LLM practice platform with validated offloading classifier for extent-of-support labeling](llm-practice-platform-offloading-classifier.md)

## Examples
-

## Key Sources
- Angxuan Chen, Jiyou Jia. (2026). Tracing GenAI Literacy: Uncovering Student-AI Interaction Patterns in Academic Writing through Epistemic Network Analysis. First International Workshop on Advancing AI Literacy with Learning Analytics (AI-LIT) @ LAK26, April 2026.
