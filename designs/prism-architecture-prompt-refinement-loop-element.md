---
type: design
id: prism-architecture-prompt-refinement-loop-element
title: Integrated adaptive-learning architecture combining content preparation, course-knowledge access, learner-state representation, and prompt-refined response generation
description: Figure 1 of the article synthesizes instructional-content preparation, course-knowledge access via retrieval, learner-state representation (affective trajectory and cognitive objective profile), an executor model, and...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: josh-dean-karan-patel-gaurangi-raul-yu-zheng-lin-jesus-pacheco-sicong-shao-shalaka-satam-soheil-salehi-pratik-satam-2026
    resource: "https://arxiv.org/abs/2611.28293"
    title: "Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293"
    author: Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam
---

# Integrated adaptive-learning architecture combining content preparation, course-knowledge access, learner-state representation, and prompt-refined response generation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Figure 1 of the article synthesizes instructional-content preparation, course-knowledge access via retrieval, learner-state representation (affective trajectory and cognitive objective profile), an executor model, and context-sensitive instructional response generation, with a prompt refiner that uses observed discrepancies to propose an updated prompt. The experiments evaluated only the dashed model-level refinement loop; content preparation, knowledge access, and platform delivery supplied architectural context without being experimentally integrated.

## Design Implications

### Context
#### Requirements
- Executor and refiner models, deterministic or annotated task references, and task-specific evaluation metrics to drive the refinement loop
#### Constraints
- Only the model-level refinement loop was evaluated; integration with a course platform, a deployed retrieval service, or student learning outcomes was not tested

### Target Learners
- Workforce learners in Industry 4.0 cyber-physical and technical education settings

### Learning Goals
- Adaptive instructional support sensitive to learner affect and the cognitive demands of technical learning objectives

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Knowledge access** (retrieve): no wiki element named. The learner's request draws on course knowledge supplied through a retrieval service.
2. **Learner-state representation** (model state): no wiki element named. The learner's current state is represented as an affective trajectory and a cognitive objective profile.
3. **Instructional response** (respond): [Adaptive Learning](../elements/adaptive-learning.md). An executor model generates instructional support sensitive to learner affect and the cognitive demands of technical learning objectives.
4. **Prompt refinement** (refine): no wiki element named. Observed discrepancies drive a refiner to propose an updated prompt, closing the evaluated model-level refinement loop.

## Related Designs
- 

## Examples
-

## Key Sources
- Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293
