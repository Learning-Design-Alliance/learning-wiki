---
type: design
id: asmart-backward-design-ai-assessment-framework
title: A-SMART–aligned backward-design framework integrating cognitive load and multimedia learning principles for AI assessment generation
description: "The article's implementation framework operationalizes backward design by aligning learning outcomes, instructional activities, and assessments."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: kiyan-tsunami-carlos-2026
    resource: "https://doi.org/10.2196/86309"
    title: "Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo. (2026). Feasibility and Acceptability of AI-Generated Formative Assessments for Patient Immunomonitoring Training: Mixed Methods Implementation Study. JMIR Formative Research. https://doi.org/10.2196/86309"
    author: Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo
---

# A-SMART–aligned backward-design framework integrating cognitive load and multimedia learning principles for AI assessment generation

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article's implementation framework operationalizes backward design by aligning learning outcomes, instructional activities, and assessments. It "integrates A-SMART learning outcomes (action-oriented, specific, measurable, achievable, relevant, and time-based) with cognitive load and multimedia learning principles to maintain theoretical rigor while enhancing scalability and efficiency in assessment design." Lectures are segmented into coherent units, each mapped to measurable learning outcomes, and prompts specify difficulty, scope, and feedback format so each generated question maps to an actionable objective.

## Design Implications

### Context
#### Requirements
- Lecture content segmented into coherent thematic units paired with learning outcomes
- Prompts specifying difficulty level, content scope, and feedback format
- Structured expert review to ensure accuracy and alignment
#### Constraints
- A-SMART supports clear outcomes but does not by itself ensure item quality or define cognitive complexity criteria
- Difficulty classification was left to the model's interpretation, with no explicit Bloom's taxonomy applied

### Target Learners
- postgraduate clinical immunologists in specialized biomedical training

### Learning Goals
- formative self-assessment aligned with intended learning outcomes in immunomonitoring

### Claims
- [Ai Generated Questions 86 Percent Expert Acceptance](../claims/ai-generated-questions-86-percent-expert-acceptance.md) [+M]
- [Ai Assessment Generation 84 Percent Time Savings](../claims/ai-assessment-generation-84-percent-time-savings.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Segmented instruction** (present): no wiki element named. Learners work through lecture content that has been segmented into coherent thematic units, each paired with a measurable learning outcome.
2. **Formative self-assessment** (assess): [Quizzes](../elements/quizzes.md). Learners answer AI-generated questions with specified difficulty and scope, each mapped to an actionable objective.
3. **Generated feedback** (feedback): no wiki element named. Learners receive feedback in the format specified for each generated question.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs

- [Backward design combined with a four-phase instructional framework (Introduction, Presentation, Practice, Application) for planning iVR learning units](flowtrainer-backward-design-four-phases.md)
- [ADDIE-based instructional design framework combining AI-supported virtual manipulatives with multimedia design principles for anatomy education](addie-ai-virtual-manipulative-anatomy-design-framework.md)

## Examples
-

## Key Sources
- Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo. (2026). Feasibility and Acceptability of AI-Generated Formative Assessments for Patient Immunomonitoring Training: Mixed Methods Implementation Study. JMIR Formative Research. https://doi.org/10.2196/86309
