---
type: design
id: genai-lecture-content-design-process
title: "Iterative lecture content design process: fine-tune, prompt for topic outline, expert mapping to ULOs, then generate and refine slides"
description: A step-by-step process for generating lecture content, shown in Figure 1.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: aakanksha-sharma-2025
    title: Aakanksha Sharma, Samar Shailendra, and Rajan Kadel. (2025). Experiences with Content Development and Assessment Design in the Era of GenAI. Pre-print version of the paper accepted in CSEE 2025.
    author: Aakanksha Sharma, Samar Shailendra, and Rajan Kadel
---

# Iterative lecture content design process: fine-tune, prompt for topic outline, expert mapping to ULOs, then generate and refine slides

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A step-by-step process for generating lecture content, shown in Figure 1. The model is first fine-tuned on custom reference material, then prompted with the course title, description and Unit Learning Outcomes to suggest subject outline topics; an expert maps topics to ULOs, and sub-topics and slides are generated and refined until the expert accepts them. The authors note: "Prompts should be refined to get the quality output."

## Design Implications

### Context
#### Requirements
- Course description and reference material as fine-tuning input
- Expert analysis and evaluation at the topic-mapping and slide-review steps
- Iterative prompt refinement until the expert accepts the output
#### Constraints
- The process "currently does not omit the need for expert instructors and thorough content evaluation for correctness"

### Target Learners
- Higher education students

### Learning Goals
- Lecture content aligned with unit learning outcomes

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Fine-tune** (customize model): no wiki element named. Fine-tune the model on custom reference material.
2. **Topic outline prompt** (suggest topics): no wiki element named. Prompt the model with the course title, description and Unit Learning Outcomes to suggest subject outline topics.
3. **Expert ULO mapping** (align topics): no wiki element named. An expert maps the suggested topics to the Unit Learning Outcomes.
4. **Generate slides** (produce content): [Lectures](../elements/lectures.md). Generate sub-topics and slides for the mapped topics.
5. **Refine until accepted** (refine output): [Review](../elements/review.md). Refine the slides and prompts iteratively until the expert accepts them.

## Related Designs
- 

## Examples
-

## Key Sources
- Aakanksha Sharma, Samar Shailendra, and Rajan Kadel. (2025). Experiences with Content Development and Assessment Design in the Era of GenAI. Pre-print version of the paper accepted in CSEE 2025.
