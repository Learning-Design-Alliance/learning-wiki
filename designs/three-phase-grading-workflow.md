---
type: design
id: three-phase-grading-workflow
title: "Three-phase grading workflow: preparation, grading and feedback, finalization"
description: The article breaks a grading process into three phases - preparation, grading and providing feedback, and finalization - each with its own tasks, and groups tasks into pedagogical and administrative types.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: federica-zoe-ricci-2024
    resource: "https://arxiv.org/abs/2309.12924"
    title: "Federica Zoe Ricci, Catalina Mari Medina, Mine Dogucu. (2024). Automated grading workflows for providing personalized feedback to open-ended data science assignments. arXiv preprint. https://arxiv.org/abs/2309.12924"
    author: Federica Zoe Ricci, Catalina Mari Medina, Mine Dogucu
---

# Three-phase grading workflow: preparation, grading and feedback, finalization

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article breaks a grading process into three phases - preparation, grading and providing feedback, and finalization - each with its own tasks, and groups tasks into pedagogical and administrative types. The tasks in the grading phase "need to be repeated for each submission to grade", which is where most grading time goes for open-ended assignments. The pattern guides which steps an automated grading workflow should target.

## Design Implications

### Context
#### Requirements
- A rubric, grade sheet, and organized submission storage set up in the preparation phase
#### Constraints
- Most time for grading open-ended data science assignments is typically spent in Phase 2, evaluating submissions and assigning grades and feedback

### Target Learners
- data science and statistics students in moderately sized classes

### Learning Goals
- timely, consistent grading and individualized feedback

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Preparation** (setup): no wiki element named. Sets up the rubric, grade sheet, and organized submission storage before any grading begins.
2. **Grading and feedback** (evaluate): [Assess performance](../elements/assess-performance.md). Evaluates each submission and assigns grades and feedback, repeating the tasks for every submission.
3. **Finalization** (finalize): no wiki element named. Completes the grading process with the final phase's own tasks.

## Related Designs
- 

## Examples
-

## Key Sources
- Federica Zoe Ricci, Catalina Mari Medina, Mine Dogucu. (2024). Automated grading workflows for providing personalized feedback to open-ended data science assignments. arXiv preprint. https://arxiv.org/abs/2309.12924
