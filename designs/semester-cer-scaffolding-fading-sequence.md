---
type: design
id: semester-cer-scaffolding-fading-sequence
title: Semester-long fading scaffold sequence for scientific argumentation
description: "The course implemented a progressive fading of argumentation scaffolds across the semester: early weeks had students label provided statements as claim, evidence, or reasoning; middle weeks had them write their own CE..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: winter-allen-2025
    resource: "https://arxiv.org/abs/2508.14759"
    title: "Winter Allen, Anand Shanker, N. Sanjay Rebello. (2025). Students' Perceptions to a Large Language Model's Generated Feedback and Scores of Argumentation Essays. arXiv preprint. https://arxiv.org/abs/2508.14759"
    author: Winter Allen, Anand Shanker, N. Sanjay Rebello
---

# Semester-long fading scaffold sequence for scientific argumentation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course implemented a progressive fading of argumentation scaffolds across the semester: early weeks had students label provided statements as claim, evidence, or reasoning; middle weeks had them write their own CER statements; and "In Weeks 11-15 of the semester students were expected to construct full and complete arguments with minimal scaffolding." By the last five weeks, students were expected to fully construct CER-based arguments, which the study then assessed with LLM feedback. The rubrics were designed to mirror this recitation scaffolding.

## Design Implications

### Context
#### Requirements
- Scaffolds must be implemented across the recitation portion of the course throughout the semester before students are expected to construct full arguments.
#### Constraints
- The article states this full process is outlined in detail by Allen et al., a separate companion work.

### Target Learners
- introductory physics students, primarily future engineers

### Learning Goals
- constructing complete claim-evidence-reasoning arguments for problem solving

### Claims
- Cer Framework Physics Argumentation Adaptation [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Label CER components** (recognize): [Conceptual Scaffolding](../elements/conceptual-scaffolding.md). Students label provided statements as claim, evidence, or reasoning.
2. **Write own CER statements** (practice): no wiki element named. Students write their own claim-evidence-reasoning statements.
3. **Full argument construction** (construct): [Argument Construction](../elements/argument-construction.md). Students construct full and complete CER-based arguments with minimal scaffolding.
4. **LLM-feedback assessment** (assess): [Provide Feedback](../elements/provide-feedback.md). The study assesses students' fully constructed CER-based arguments with LLM feedback.

## Principles Applied
- [Scaffolding and Fading](../principles/scaffolding-and-fading.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Winter Allen, Anand Shanker, N. Sanjay Rebello. (2025). Students' Perceptions to a Large Language Model's Generated Feedback and Scores of Argumentation Essays. arXiv preprint. https://arxiv.org/abs/2508.14759
