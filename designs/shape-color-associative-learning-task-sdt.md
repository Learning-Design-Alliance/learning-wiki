---
type: design
id: shape-color-associative-learning-task-sdt
title: "Trial-and-error shape–color associative learning task scored with Signal Detection Theory d'"
description: A computerized associative learning task in which 12 abstract two-dimensional shapes had to be associated with one of four colors through trial-and-error feedback, with yes/no responses to target or lure color-shape p...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-26
sources:
  - id: raynal-2024
    resource: "https://doi.org/10.1038/s41539-024-00236-8"
    title: "Raynal, E., Schipper, K., Brandner, C., Ruggeri, P. & Barral, J. (2024). Electrocortical correlates of attention differentiate individual capacity in associative learning. npj Science of Learning. https://doi.org/10.1038/s41539-024-00236-8"
    author: "Raynal, E., Schipper, K., Brandner, C., Ruggeri, P. & Barral, J"
---

# Trial-and-error shape–color associative learning task scored with Signal Detection Theory d'

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A computerized associative learning task in which 12 abstract two-dimensional shapes had to be associated with one of four colors through trial-and-error feedback, with yes/no responses to target or lure color-shape pairings. Performance is scored with the Signal Detection Theory index d', which the authors chose because it "allows us to assess the impact of attentional processes on perceptual sensitivity" while minimizing response bias. The task was designed to avoid ceiling effects in non-clinical populations and permits SDT indices over classical behavioral measures.

## Design Implications

### Context
#### Requirements
- Difficulty must be calibrated to the sample population; associations count as learned once responses within the last 48 trials exceed 95% correct
#### Constraints
- The task was demanding: 19 participants failed to reach the criterion within the 504-trial maximum
- The task may exhibit a directional response bias; the authors suggest a counterbalanced response-button design could mitigate this

### Target Learners
- young healthy adults (18–32 years)

### Learning Goals
- associative learning of shape–color pairings

### Claims
- [Large Individual Differences Associative Learning Task](../claims/large-individual-differences-associative-learning-task.md) [+M]
- [P1 Topography Precuneus Associative Learning Capacity](../claims/p1-topography-precuneus-associative-learning-capacity.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Trial-and-error association learning** (practice): [Drill & Practice](../elements/drill-practice.md). Repeatedly answers yes/no to target and lure shape–color pairings, learning the 12 shape–color associations through feedback on each trial.
2. **Learning-criterion check** (assess mastery): [Assess performance](../elements/assess-performance.md). Continues until responses in the last 48 trials exceed 95% correct, or until the 504-trial maximum is reached.
3. **Signal Detection Theory scoring** (measure): no wiki element named. Performance is scored with the d' index to assess the impact of attentional processes on perceptual sensitivity while minimizing response bias.

## Related Designs
- 

## Examples
-

## Key Sources
- Raynal, E., Schipper, K., Brandner, C., Ruggeri, P. & Barral, J. (2024). Electrocortical correlates of attention differentiate individual capacity in associative learning. npj Science of Learning. https://doi.org/10.1038/s41539-024-00236-8
