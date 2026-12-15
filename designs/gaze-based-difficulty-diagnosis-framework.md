---
type: design
id: gaze-based-difficulty-diagnosis-framework
title: Gaze-based diagnosis of content-related student difficulties for misconception-driven adaptive feedback
description: An adaptive educational system framework in which eye tracking data collected during problem solving is used to diagnose not only that a learner needs help but which specific content-related difficulty they have, enab...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: kennel-2025
    resource: "https://doi.org/10.1007/s40593-024-00447-5"
    title: "Kennel, K., Ishimaru, S., Küchemann, S., Steinert, S., Kuhn, J., & Ruzika, S. (2025). Gaze-Based Prediction of Students' Math Difficulties - A Time Dynamic Machine Learning Approach to Enable Early Individual Assistance. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00447-5"
    author: "Kennel, K., Ishimaru, S., Küchemann, S., Steinert, S., Kuhn, J., & Ruzika, S"
---

# Gaze-based diagnosis of content-related student difficulties for misconception-driven adaptive feedback

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An adaptive educational system framework in which eye tracking data collected during problem solving is used to diagnose not only that a learner needs help but which specific content-related difficulty they have, enabling misconception-driven feedback during the solution process. The article states that "to the best of our knowledge, there is no system that makes diagnosis about the problem-solving strategy and that is able to predict specific content-related student difficulties on the basis of gaze data." The framework rests on the eye-mind hypothesis linking gaze direction to cognitive processing.

## Design Implications

### Context
#### Requirements
- RTA protocols or equivalent coding to establish difficulty categories
- expert rating to determine relevant AOIs
#### Constraints
- The link between gaze data and cognitive processes is ambiguous, as longer looks may reflect struggle or knowledge integration

### Target Learners
- upper-secondary mathematics students

### Learning Goals
- identifying student difficulties in graphical differentiation

### Claims
- [Gaze Prediction Specific Math Difficulties Multiclass](../claims/gaze-prediction-specific-math-difficulties-multiclass.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Problem solving** (practice): no wiki element named. Solves graphical differentiation problems while eye tracking captures their gaze during the solution process.
2. **Gaze-based diagnosis** (diagnose): [Assess performance](../elements/assess-performance.md). Gaze data is used to identify which specific content-related difficulty the learner has, not only that help is needed.
3. **Misconception-driven feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receives feedback targeted to the diagnosed misconception while still working through the problem.

## Related Designs
- 

## Examples
-

## Key Sources
- Kennel, K., Ishimaru, S., Küchemann, S., Steinert, S., Kuhn, J., & Ruzika, S. (2025). Gaze-Based Prediction of Students' Math Difficulties - A Time Dynamic Machine Learning Approach to Enable Early Individual Assistance. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00447-5
