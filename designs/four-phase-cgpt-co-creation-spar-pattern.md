---
type: design
id: four-phase-cgpt-co-creation-spar-pattern
title: Four-phase iterative cGPT co-creation process with SPAR reflective logging
description: "The article describes a reusable co-creation pattern with four construction phases: Creation (writing the system prompt and selecting knowledge-base files), Refinement (iterative testing, prompt editing, and SPAR refl..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-13
sources:
  - id: lo-s-2026
    resource: "https://doi.org/10.3389/feduc.2026.1818781"
    title: "Lo S, Lea T, Mavromoustakos A, Joseph B, Yii M, Exintaris B, Karunaratne N, Pearson DL, Ritchie T, Yuriev E and Pyun J (2026) Co-creating custom GPTs: an autoethnographic study of undergraduate students as partners in generative AI innovation. Front. Educ. 11:1818781. https://doi.org/10.3389/feduc.2026.1818781"
    author: Lo S, Lea T, Mavromoustakos A, Joseph B, Yii M, Exintaris B, Karunaratne N, Pearson DL, Ritchie T, Yuriev E and Pyun J
---

# Four-phase iterative cGPT co-creation process with SPAR reflective logging

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes a reusable co-creation pattern with four construction phases: Creation (writing the system prompt and selecting knowledge-base files), Refinement (iterative testing, prompt editing, and SPAR reflections), Consolidation (finalising prompts and merging versions), and Evaluation (scoring responses to ten evaluation questions). Throughout, students wrote SPAR reflections — "Stimulus (Prompt sent to GPT), Processing (GPT's response), Analysis (Evaluation of GPT response based on design principles) and Reflection (Next steps based on GPT response)" — which informed system prompt adjustment until satisfactory accuracy and instruction adherence were reached.

## Design Implications

### Context
#### Requirements
- Regular student-academic team meetings (weekly to twice weekly) for testing and refinement, and design principles focused on clear, accurate and consistent responses
#### Constraints
- The overall process from construction to implementation lasted two to six weeks, depending on the cGPT's topic, students' prior experience, and availability of resources such as system prompt templates

### Target Learners
- undergraduate students without extensive prior research experience

### Learning Goals
- AI literacy, teamwork, and project management
- iterative design and evaluative judgment

### Claims
- [Continued Interaction Improves Cgpt Instruction Adherence](../claims/continued-interaction-improves-cgpt-instruction-adherence.md) [+M]
- [Cgpt Small Edits Unpredictable Response Effects](../claims/cgpt-small-edits-unpredictable-response-effects.md) [+M]

## Patterns Used
- [Structured AI Prompting Cycle](../patterns/structured-ai-prompting-cycle.md): co-creating a custom GPT: students craft system prompts, test and interrogate GPT responses, evaluate them against explicit design principles via SPAR reflections, and refine prompts iteratively until responses are accurate and instruction-adherent

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Creation** (construct): no wiki element named. Students write the system prompt and select the knowledge-base files for their custom GPT.
2. **Refinement** (iterate): [Revision](../elements/revision.md). Students iteratively test the cGPT, edit the prompt, and log SPAR reflections that inform adjustment until responses are accurate and instruction-adherent.
3. **Consolidation** (finalize): no wiki element named. Students finalise the prompts and merge versions.
4. **Evaluation** (evaluate): [Assess performance](../elements/assess-performance.md). Students score the cGPT's responses to ten evaluation questions.

## Principles Applied
- [Reflection](../principles/reflection.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Lo S, Lea T, Mavromoustakos A, Joseph B, Yii M, Exintaris B, Karunaratne N, Pearson DL, Ritchie T, Yuriev E and Pyun J (2026) Co-creating custom GPTs: an autoethnographic study of undergraduate students as partners in generative AI innovation. Front. Educ. 11:1818781. https://doi.org/10.3389/feduc.2026.1818781
