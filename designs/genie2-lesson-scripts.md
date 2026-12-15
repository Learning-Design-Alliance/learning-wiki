---
type: design
id: genie2-lesson-scripts
title: "Detailed lesson scripts capturing expert teachers' instructional decision-making"
description: For each objective, an expert Russian teacher writes a detailed script describing how they would present it, including material presented to students plus bracketed instructions for which questions to ask and how to r...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: khachatryan-2014
    resource: "https://doi.org/10.1007/s40593-014-0019-7"
    title: "Khachatryan, G. A., Romashov, A. V., Khachatryan, A. R., Gaudino, S. J., Khachatryan, J. M., Guarian, K. R., & Yufa, N. V. (2014). Reasoning Mind Genie 2: An Intelligent Tutoring System as a Vehicle for International Transfer of Instructional Methods in Mathematics. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-014-0019-7"
    author: "Khachatryan, G. A., Romashov, A. V., Khachatryan, A. R., Gaudino, S. J., Khachatryan, J. M., Guarian, K. R., & Yufa, N. V"
---

# Detailed lesson scripts capturing expert teachers' instructional decision-making

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
For each objective, an expert Russian teacher writes a detailed script describing how they would present it, including material presented to students plus bracketed instructions for which questions to ask and how to respond to different answers. An early failure led to redesign: initial textbook-style Theory content involved little student activity, so the system was changed to ask students questions on every screen, or roughly every half minute. Curriculum developers then revise scripts for cultural fit while a lead teacher reviews to ensure the mathematical and pedagogical structure is preserved.

## Design Implications

### Context
#### Requirements
- Expert teacher authors, translation to English, curriculum developer revision, and lead-teacher review
- Scripts must preserve the mathematical and pedagogical structure through revision
#### Constraints
- The level of detail of the scripts varies considerably from teacher to teacher, especially in the degree of interactivity

### Target Learners
- Grades 2–6 students studying mathematics through Genie 2

### Learning Goals
- Delivery of content-specific expert teaching practices, including questioning, explanations, and misconception handling

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Expert presentation** (present content): [Direct instruction](../elements/direct-instruction.md). Receives the expert teacher's scripted presentation of the material for each objective.
2. **Continuous questioning** (elicit answers): [Structured Questioning](../elements/structured-questioning.md). Answers the questions the script poses on every screen, roughly every half minute.
3. **Scripted responses** (respond adaptively): [Addressing Student Misconceptions](../elements/addressing-student-misconceptions.md). Gets the script's planned response to their answer, including handling of misconceptions.

## Related Designs
- Genie2 Its System

## Examples
-

## Key Sources
- Khachatryan, G. A., Romashov, A. V., Khachatryan, A. R., Gaudino, S. J., Khachatryan, J. M., Guarian, K. R., & Yufa, N. V. (2014). Reasoning Mind Genie 2: An Intelligent Tutoring System as a Vehicle for International Transfer of Instructional Methods in Mathematics. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-014-0019-7
