---
type: design
id: obstacle-course-enrichment-paradigm
title: "Obstacle Course (OC): a controlled-delivery rodent enrichment paradigm with an exercise-matched Control Course"
description: "The Obstacle Course is an enrichment paradigm delivered outside animal housing that \"enables systematic control over animal engagement with enrichment stimuli\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: gattas-2022
    resource: "https://doi.org/10.1038/s41539-022-00134-x"
    title: "Gattas, S., Collett, H. A., Huff, A. E., Creighton, S. D., Weber, S. E., Buckhalter, S. S., Manning, S. A., Ryait, H. S., McNaughton, B. L., & Winters, B. D. (2022). A rodent obstacle course procedure controls delivery of enrichment and enhances complex cognitive functions. npj Science of Learning. https://doi.org/10.1038/s41539-022-00134-x"
    author: "Gattas, S., Collett, H. A., Huff, A. E., Creighton, S. D., Weber, S. E., Buckhalter, S. S., Manning, S. A., Ryait, H. S., McNaughton, B. L., & Winters, B. D"
---

# Obstacle Course (OC): a controlled-delivery rodent enrichment paradigm with an exercise-matched Control Course

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (6 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 6 claims rest on one study

## Description
The Obstacle Course is an enrichment paradigm delivered outside animal housing that "enables systematic control over animal engagement with enrichment stimuli". Mice run a square track filled with 12 object-based obstacles for 1 h/day, 6 days/week for 9 weeks; two new obstacles are added and three rearrangements made per session, so mice experienced 132 obstacles over the enrichment period. An exercise-matched Control Course (CC) uses 12 fixed hurdles, identical in size and run for a fixed duration, serving "as a control for physical exercise". Beam sensors and an Arduino board track lap times.

## Design Implications

### Context
#### Requirements
- Mice must interact with each obstacle before proceeding through the track, and enrichment level can be matched across animals by fixing duration spent on the course or the number of laps completed
#### Constraints
- The authors note the labor-intensive nature of running each animal daily for an hour limited the number of mice per group; the study tested male mice only

### Target Learners
- rodent models (male C57BL/6 mice) in neuroscience research on enrichment and cognition

### Learning Goals
- higher-order cognition: categorization, perceptual invariance, cross-modal integration, long-term object and spatial memory, cognitive flexibility

### Claims
- [Oc Enrichment Enhances Long Term Object Recognition](../claims/oc-enrichment-enhances-long-term-object-recognition.md) [+M]
- [Oc Enrichment Enhances Object Location Memory](../claims/oc-enrichment-enhances-object-location-memory.md) [+M]
- [Oc Cc Training Enhances Reversal Learning](../claims/oc-cc-training-enhances-reversal-learning.md) [+M]
- [Oc Enrichment Enhances Object Category Recognition](../claims/oc-enrichment-enhances-object-category-recognition.md) [+M]
- [Oc Enrichment Cross Modal Object Recognition](../claims/oc-enrichment-cross-modal-object-recognition.md) [+M]
- [Oc Enrichment View Invariant Object Recognition](../claims/oc-enrichment-view-invariant-object-recognition.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Run the obstacle course** (engage): [Practice](../elements/practice.md). Mice run a square track of 12 object-based obstacles, interacting with each one before proceeding.
2. **Meet changing obstacles** (vary): no wiki element named. Each session adds two new obstacles and rearranges three, so mice experience 132 obstacles over the enrichment period.
3. **Repeat daily over nine weeks** (spaced practice): [Spaced Repetition](../elements/spaced-repetition.md). Sessions recur 1 h/day, 6 days/week for 9 weeks rather than in a single massed exposure.
4. **Lap-time monitoring** (measure): [Assess performance](../elements/assess-performance.md). Beam sensors and an Arduino board record lap times so enrichment level can be matched by fixing duration or laps completed.

## Related Designs
- 

## Examples
-

## Key Sources
- Gattas, S., Collett, H. A., Huff, A. E., Creighton, S. D., Weber, S. E., Buckhalter, S. S., Manning, S. A., Ryait, H. S., McNaughton, B. L., & Winters, B. D. (2022). A rodent obstacle course procedure controls delivery of enrichment and enhances complex cognitive functions. npj Science of Learning. https://doi.org/10.1038/s41539-022-00134-x
