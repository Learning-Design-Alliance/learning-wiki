---
type: design
id: gulf-of-envisioning-framework-prompting
title: Gulf of Envisioning framework as a design lens for prompting instruction
description: The article adopts the Gulf of Envisioning framework (Subramonyam et al.) to explain why learners may fail even when using powerful AI tools, and uses it to organize its intervention.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: keith-tran-2026
    resource: "https://arxiv.org/abs/2606.30547"
    title: "Keith Tran, Samiha Marwan, and Thomas Price. (2026). Teaching Prompt-Based Programming with LLMs: A 45-Minute Lesson with Guided Practice for End-User Programmers. https://arxiv.org/abs/2606.30547"
    author: Keith Tran, Samiha Marwan, and Thomas Price
---

# Gulf of Envisioning framework as a design lens for prompting instruction

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article adopts the Gulf of Envisioning framework (Subramonyam et al.) to explain why learners may fail even when using powerful AI tools, and uses it to organize its intervention. "By scaffolding learners' ability to describe the problem (capability), phrase prompts effectively (instruction), and assess output quality (intentionality), we aim to reduce the cognitive gap between intent and implementation." The lesson's five learning objectives are aligned with the framework's three gaps, framing prompt-based programming as a learnable CS-specific skill.

## Design Implications

### Context
#### Requirements
- Instruction and practice addressing each of the three dimensions: capability, instruction, and intentionality
#### Constraints
- Applied in this article to prompt-based programming tasks where learners specify computational intent in natural language

### Target Learners
- end-user programmers
- novices using LLMs for programming

### Learning Goals
- expressing computational intent clearly to LLMs
- evaluating LLM-generated code

### Claims
- [Reusable Prompt Template For Llm Code Generation](reusable-prompt-template-for-llm-code-generation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Describe the problem** (frame intent): no wiki element named. Scaffold learners' ability to describe the problem, specifying computational intent in natural language.
2. **Phrase the prompt** (communicate intent): [Provide guidance](../elements/provide-guidance.md). Scaffold learners' ability to phrase prompts effectively to the LLM.
3. **Assess the output** (evaluate output): no wiki element named. Scaffold learners' ability to assess the quality of the LLM-generated code.

## Related Designs
- 

## Examples
-

## Key Sources
- Keith Tran, Samiha Marwan, and Thomas Price. (2026). Teaching Prompt-Based Programming with LLMs: A 45-Minute Lesson with Guided Practice for End-User Programmers. https://arxiv.org/abs/2606.30547
