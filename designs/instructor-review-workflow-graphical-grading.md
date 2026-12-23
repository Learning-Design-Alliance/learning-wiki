---
type: design
id: instructor-review-workflow-graphical-grading
title: Proposed instructor review workflow for AI graphical grading
description: "Figure 11 outlines a \"possible system for reviewing graphical grading before classroom use\": an instructor supplies the exercise, rubric, and an illustrative reference graph; the system generates varied responses, gra..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: zammel-2026
    resource: "https://arxiv.org/abs/2611.22726"
    title: "Zammel, O., Soares, C., Carvalhido, F., & Kortemeyer, G. (2026). Stress Testing a Multimodal Large Language Model Grading Assistant on Kinematics Graph Reading. arXiv preprint. https://arxiv.org/abs/2611.22726"
    author: "Zammel, O., Soares, C., Carvalhido, F., & Kortemeyer, G"
---

# Proposed instructor review workflow for AI graphical grading

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Figure 11 outlines a "possible system for reviewing graphical grading before classroom use": an instructor supplies the exercise, rubric, and an illustrative reference graph; the system generates varied responses, grades them with the intended configuration, and presents selected images alongside criterion-level awards, explanations, and diagnostic stress-signal summaries. The reference graph guides generation but is not supplied to the grader. Reviewed examples and instructor judgments could be retained for checks after changes to the rubric, prompt, or model, with automated suggestions remaining an instructor decision.

## Design Implications

### Context
#### Requirements
- An instructor-supplied exercise, rubric, and illustrative reference graph used for generation without being given to the grader.
#### Constraints
- The integrated review and revision workflow has not been evaluated in this study; automated suggestions are described as a prospective extension.

### Target Learners
- instructors adopting AI grading assistants for graphical physics assessment

### Learning Goals
- valid interpretation of kinematics graph submissions

### Claims
- [Stress Testing And Instructor Review Before Classroom Use](../strategies/stress-testing-and-instructor-review-before-classroom-use.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Supply materials** (set up): no wiki element named. The instructor supplies the exercise, rubric, and an illustrative reference graph that guides generation but is not given to the grader.
2. **Generate varied responses** (generate): no wiki element named. The system generates varied responses to the supplied exercise for review.
3. **Grade with intended configuration** (stress-test): no wiki element named. The generated responses are graded with the intended grading configuration.
4. **Present graded examples** (present): no wiki element named. Selected images are shown to the instructor alongside criterion-level awards, explanations, and diagnostic stress-signal summaries.
5. **Instructor review** (critique): [AI Output Critique](../elements/ai-output-critique.md). The instructor reviews the AI-generated graded examples before classroom use, with automated suggestions remaining an instructor decision.
6. **Retain for checks** (retain): no wiki element named. Reviewed examples and instructor judgments are kept for checks after changes to the rubric, prompt, or model.

## Related Designs
- 

## Examples
-

## Key Sources
- Zammel, O., Soares, C., Carvalhido, F., & Kortemeyer, G. (2026). Stress Testing a Multimodal Large Language Model Grading Assistant on Kinematics Graph Reading. arXiv preprint. https://arxiv.org/abs/2611.22726
