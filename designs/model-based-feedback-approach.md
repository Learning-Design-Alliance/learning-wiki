---
type: design
id: model-based-feedback-approach
title: Model-Based Feedback Approach
description: "A framework in which feedback is generated automatically from comparisons between a learner's externalized mental model (as a concept map or causal diagram) and an expert reference model."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-03
sources:
  - id: ifenthaler-2010
    resource: "https://doi.org/10.1080/15391523.2010.10782564"
    title: "Ifenthaler, D. (2010). Bridging the Gap between Expert-Novice Differences: The Model-Based Feedback Approach. Journal of Research on Technology in Education, 43(2), 103-117. https://doi.org/10.1080/15391523.2010.10782564"
    author: Ifenthaler, D
---

# Model-Based Feedback Approach

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A framework in which feedback is generated automatically from comparisons between a learner's externalized mental model (as a concept map or causal diagram) and an expert reference model. Two novel forms are introduced: cutaway feedback, which includes all propositions of the learner's model with semantically correct vertices highlighted, and discrepancy feedback, which includes only propositions with no semantic similarity to the expert model. The approach aims to restructure underlying representations and bridge expert-novice differences.

## Design Implications

### Context
#### Requirements
- Requires a computer-based environment (HIMATT) capable of automatically generating standardized graphical re-representations on the fly
#### Constraints
- Feedback is based on comparison with a single expert reference representation

### Target Learners
- university students

### Learning Goals
- domain-specific conceptual understanding
- expertise development

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Externalize mental model** (externalize): [Concept Map](../elements/concept-map.md). The learner represents their understanding as a concept map or causal diagram.
2. **Automated comparison feedback** (compare): [Provide Feedback](../elements/provide-feedback.md). The environment generates cutaway or discrepancy feedback by comparing the learner's model to an expert reference model.
3. **Restructure representation** (revise): no wiki element named. The learner's underlying representation is restructured to bridge the expert-novice gap.

## Related Designs
- 

## Examples
-

## Key Sources
- Ifenthaler, D. (2010). Bridging the Gap between Expert-Novice Differences: The Model-Based Feedback Approach. Journal of Research on Technology in Education, 43(2), 103-117. https://doi.org/10.1080/15391523.2010.10782564
