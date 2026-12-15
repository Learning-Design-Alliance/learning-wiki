---
type: design
id: three-step-human-ai-mcq-prototype-model
title: Three-step human–AI co-creation model for generating MCQ prototypes
description: "A goal-oriented conceptual model in which a teacher and several commonly available AIs co-create MCQ prototypes through three prompts: building a concept map from educational text or learning objectives, formulating r..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: krushynska-2025
    title: "Krushynska, T., Ursin, J., & Heilala, V. (2025). AI-Assisted Model for Generating Multiple-Choice Questions. University of Jyväskylä."
    author: "Krushynska, T., Ursin, J., & Heilala, V"
---

# Three-step human–AI co-creation model for generating MCQ prototypes

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A goal-oriented conceptual model in which a teacher and several commonly available AIs co-create MCQ prototypes through three prompts: building a concept map from educational text or learning objectives, formulating real-world questions with correct one-phrase answers, and generating complete MCQs meeting nine quality criteria. Human revision follows each prompt before the next is set, and each prompt is assigned to the AI that performed it best. The article states the model "positions AI as a supportive instrument that enhances the productivity of MCQ developers and reduces educators’ workload, rather than as a substitute for human judgment."

## Design Implications

### Context
#### Requirements
- A teacher with subject-matter and pedagogical expertise but no specialized IT competencies, access to several freely available LLM tools, and educational text or learning objectives as input
#### Constraints
- Effectiveness was established under simulated conditions, not yet in teachers' real practice; the authors note real evidence "would be obtained through an empirical study"

### Target Learners
- university students in natural science disciplines (biology, microbiology, biochemistry, immunology)

### Learning Goals
- assessment of higher-order thinking skills and knowledge application in real-world situations

### Claims
- [Multi Step Prompt Model Mcq Prototypes](../claims/multi-step-prompt-model-mcq-prototypes.md) [+M]
- [Distributing Prompts Among Ais Mcq](../claims/distributing-prompts-among-ais-mcq.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Concept mapping** (structure knowledge): [Concept Map](../elements/concept-map.md). The teacher prompts an AI to build a concept map from the educational text or learning objectives, then revises the output before the next prompt is set.
2. **Question formulation** (formulate questions): [Question Formulation](../elements/question-formulation.md). The teacher prompts an AI to formulate real-world questions with correct one-phrase answers, with human revision before moving on.
3. **MCQ generation** (generate MCQs): no wiki element named. The teacher prompts an AI to generate complete MCQs meeting nine quality criteria, with human revision closing the step.

## Related Designs
- 

## Examples
-

## Key Sources
- Krushynska, T., Ursin, J., & Heilala, V. (2025). AI-Assisted Model for Generating Multiple-Choice Questions. University of Jyväskylä.
