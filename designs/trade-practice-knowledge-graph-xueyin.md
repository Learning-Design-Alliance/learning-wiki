---
type: design
id: trade-practice-knowledge-graph-xueyin
title: Course knowledge graph with Xueyin Online Platform smart course resources
description: A systematic disciplinary knowledge graph for International Trade Practice built via named entity recognition and relation extraction over textbooks and MOOC transcripts, identifying 123 edges and 349 nodes of knowled...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: yin-x-and-chen-f-2026
    resource: "https://doi.org/10.3389/fpsyg.2026.1807137"
    title: "Yin X and Chen F (2026) Reshaping the resilient educational ecosystem in the intelligent era: a case study of the CLIL course of international trade practice. Front. Psychol. 17:1807137. https://doi.org/10.3389/fpsyg.2026.1807137"
    author: Yin X and Chen F
---

# Course knowledge graph with Xueyin Online Platform smart course resources

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A systematic disciplinary knowledge graph for International Trade Practice built via named entity recognition and relation extraction over textbooks and MOOC transcripts, identifying 123 edges and 349 nodes of knowledge points. It establishes mastery thresholds and connects knowledge points to resources, providing "foundational support for adaptive learning, after-school study, and distance learning". At Hangzhou City University it integrates 43 MOOC videos totaling 463 min, 10 units of courseware, 1 self-compiled textbook, and 315 test questions through the Xueyin Online Platform.

## Design Implications

### Context
#### Requirements
- a 75% mastery threshold on prerequisite Xueyin knowledge nodes before progression to the next knowledge point
#### Constraints
- 

### Target Learners
- undergraduate Business English majors in an elective International Trade Practice course

### Learning Goals
- semantic aggregation of educational resources and knowledge navigation
- adaptive learning based on proficiency rates

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Navigate the knowledge graph** (orient): [Hypertext Navigation](../elements/hypertext-navigation.md). Learners navigate the disciplinary knowledge graph linking 349 knowledge points to resources.
2. **Study a knowledge point** (instruct): no wiki element named. Learners study the current knowledge point with its linked videos, courseware, and textbook.
3. **Answer test questions** (assess): [Assess performance](../elements/assess-performance.md). Learners answer test questions on the Xueyin platform to demonstrate proficiency.
4. **Mastery gate** (gate): [Mastery Progression](../elements/mastery-progression.md). Learners may progress to the next knowledge point only after reaching 75% mastery on prerequisite nodes.
5. **Adaptive path** (adapt): [Adaptive Learning](../elements/adaptive-learning.md). The platform tailors subsequent after-school and distance study to each learner's proficiency rates.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Yin X and Chen F (2026) Reshaping the resilient educational ecosystem in the intelligent era: a case study of the CLIL course of international trade practice. Front. Psychol. 17:1807137. https://doi.org/10.3389/fpsyg.2026.1807137
