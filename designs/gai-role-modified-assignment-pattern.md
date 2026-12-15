---
type: design
id: gai-role-modified-assignment-pattern
title: "One assignment, three GAI role implementations: tutor, teammate, and tool modifications"
description: The article presents a reusable assignment design pattern in which a single marketing assignment is modified for each GAI role.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: narang-2025
    resource: "https://doi.org/10.1177/07439156251328237"
    title: "Narang, Unnati, Vishal Sachdev, and Ruichun Liu. (2025). When AI Wears Many Hats: The Role of Generative Artificial Intelligence in Marketing Education. Journal of Public Policy & Marketing. https://doi.org/10.1177/07439156251328237"
    author: Narang, Unnati, Vishal Sachdev, and Ruichun Liu
---

# One assignment, three GAI role implementations: tutor, teammate, and tool modifications

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article presents a reusable assignment design pattern in which a single marketing assignment is modified for each GAI role. In a social media marketing assignment on viral campaigns, the tutor version uses a Socratic dialogue with GAI as an expert guide, the teammate version has students collaborate with GAI while maintaining a critical approach, and the tool version restricts GAI to data gathering and analysis while requiring independent recommendations. The pattern advances specific learning objectives within the role framework.

## Design Implications

### Context
#### Requirements
- Instructors provide explicit instructions (system prompts) to the GAI chatbot for each role
- Assignment instructions specify appropriate use cases for GAI
#### Constraints
- The tool implementation requires that final analysis and recommendations be independently formulated by students

### Target Learners
- undergraduate marketing students

### Learning Goals
- theoretical understanding
- collaborative problem-solving
- independent analysis with AI support

### Claims
- [Gai Tutor Teammate Tool Coi Framework](gai-tutor-teammate-tool-coi-framework.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Configure the GAI role** (set up): no wiki element named. The instructor gives the GAI chatbot explicit system prompts that establish it as tutor, teammate, or tool.
2. **Brief the assignment** (frame): no wiki element named. Assignment instructions tell students which uses of GAI are appropriate for the viral-campaign task.
3. **Work with GAI in its role** (engage): [Structured Questioning](../elements/structured-questioning.md). Students carry out the social media marketing assignment through Socratic dialogue with GAI, collaboration with GAI, or GAI-restricted data gathering.
4. **Formulate recommendations independently** (consolidate): [Data Analysis](../elements/data-analysis.md). Students produce the final analysis and recommendations themselves rather than relying on GAI output.

## Related Designs
- 

## Examples
-

## Key Sources
- Narang, Unnati, Vishal Sachdev, and Ruichun Liu. (2025). When AI Wears Many Hats: The Role of Generative Artificial Intelligence in Marketing Education. Journal of Public Policy & Marketing. https://doi.org/10.1177/07439156251328237
