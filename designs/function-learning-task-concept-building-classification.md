---
type: design
id: function-learning-task-concept-building-classification
title: Laboratory function-learning task for classifying concept-building approaches
description: "A computer-paced laboratory task, unrelated to course content, used to index each student's concept-building approach."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: mcdaniel-mark-a-2022
    resource: "https://doi.org/10.1187/cbe.21-12-0335"
    title: "McDaniel Mark A., Cahill Michael J., Frey Regina F., Limeri Lisa B., Lemons Paula P. (2022). Learning Introductory Biology: Students' Concept-Building Approaches Predict Transfer on Biology Exams. CBE—Life Sciences Education. https://doi.org/10.1187/cbe.21-12-0335"
    author: McDaniel Mark A., Cahill Michael J., Frey Regina F., Limeri Lisa B., Lemons Paula P
---

# Laboratory function-learning task for classifying concept-building approaches

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A computer-paced laboratory task, unrelated to course content, used to index each student's concept-building approach. Students predict an output variable (amount of Beros released) from an input variable (amount of Zebon absorbed) across 200–260 training trials following an inverted-V function, then complete 36 no-feedback test trials with novel inputs. Extrapolation mean absolute error is compared against the simple exemplar model's MAE of 34.72 with 95% confidence intervals to classify learners as exemplar or abstraction learners. The task takes approximately 40 minutes and was administered online outside class.

## Design Implications

### Context
#### Requirements
- Students must reach a learning criterion (final training block MAE < 10) for classification; those with MAE ≥ 10 cannot be classified because "with incomplete learning, transfer patterns are not diagnostic of a particular learning approach"
#### Constraints
- Administered online, which the authors suspect contributed to low effort and failure to meet the learning criterion for many students

### Target Learners
- undergraduate introductory biology students

### Learning Goals
- diagnosing individual differences in concept-building approach independent of course content

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Training trials** (practice): no wiki element named. Predict Beros released from Zebon absorbed across 200–260 training trials to reach the learning criterion.
2. **No-feedback test** (transfer): [Transfer Tasks](../elements/transfer-tasks.md). Complete 36 no-feedback test trials with novel inputs.
3. **Classification** (classify): [Assess performance](../elements/assess-performance.md). Extrapolation MAE is compared against the exemplar model's benchmark to classify the learner as exemplar or abstraction.

## Related Designs
- 

## Examples
-

## Key Sources
- McDaniel Mark A., Cahill Michael J., Frey Regina F., Limeri Lisa B., Lemons Paula P. (2022). Learning Introductory Biology: Students' Concept-Building Approaches Predict Transfer on Biology Exams. CBE—Life Sciences Education. https://doi.org/10.1187/cbe.21-12-0335
