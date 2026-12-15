---
type: design
id: bloom-mastery-pcp-module-design
title: "Six-module Bloom's taxonomy sequence with Mastery Learning formative-assessment retakes at an 80% threshold"
description: "A six-module instructional sequence organized by the Revised Bloom's taxonomy (Remember, Understand, Apply, Analyze, Evaluate, Create), each module ending in a formative assessment (FA) and a summative assessment (SA)."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: c-srinivas-2025
    resource: "https://arxiv.org/abs/2506.10164"
    title: "C. Srinivas, E.E. Firat, R. S. Laramee, A. P. Joshi. (2025). Mastery Learning Improves Performance on Complex Tasks on PCP Literacy Test. https://arxiv.org/abs/2506.10164"
    author: C. Srinivas, E.E. Firat, R. S. Laramee, A. P. Joshi
---

# Six-module Bloom's taxonomy sequence with Mastery Learning formative-assessment retakes at an 80% threshold

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A six-module instructional sequence organized by the Revised Bloom's taxonomy (Remember, Understand, Apply, Analyze, Evaluate, Create), each module ending in a formative assessment (FA) and a summative assessment (SA). In the Mastery Learning variant, students who "score less than 80% on the FA" "retake the FA after reviewing the instructional material" before continuing to the SA, while control students proceed to the SA regardless of FA score and without feedback.

## Design Implications

### Context
#### Requirements
- Modules are completed in order of increasing complexity, students receive feedback on their answers after each FA attempt, and instructional material (text, videos) must be available for review before retaking.
#### Constraints
- ML was incorporated only into the Remember, Understand, Analyze, and Evaluate modules; there are no FA questions for the Apply and Create modules because students are drawing PCPs and learning occurs in an applied setting.

### Target Learners
- undergraduate students in a data visualization course

### Learning Goals
- developing literacy with Parallel Coordinate Plots across the six cognitive processes of the Revised Bloom's taxonomy

### Claims
- [Ml Outperforms Control Analyze Module](../claims/ml-outperforms-control-analyze-module.md) [+M]
- [Fa Retakes Improve Pcp Module Scores](../claims/fa-retakes-improve-pcp-module-scores.md) [+M]

## Patterns Used
- [Mastery Learning](../patterns/mastery-learning.md): gating progress through each module: students scoring below the 80% criterion on the formative assessment review the instructional material and retake it before advancing to the summative assessment

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Bloom-ordered modules** (sequence): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Complete the six modules from Remember to Create in order of increasing complexity.
2. **Module study** (instruct): no wiki element named. Study the module's instructional material, drawing PCPs in the applied modules.
3. **Formative assessment** (check): [Formative Assessment](../elements/formative-assessment.md). Take the FA that ends each module.
4. **FA feedback** (correct): [Provide Feedback](../elements/provide-feedback.md). Receive feedback on answers after each FA attempt.
5. **Remediate and retake** (remediate): [Mastery criterion with remediation and retesting](../elements/mastery-criterion-remediation.md). If the FA score is below 80%, review the instructional material and retake the FA.
6. **Summative assessment** (assess): [Summative Assessment](../elements/summative-assessment.md). Advance to the module's SA once the FA criterion is met.

## Principles Applied
- [Mastery Learning](../principles/mastery-learning.md)

## Related Designs

- Btpl Open Pcp Literacy Test
- [Six laboratory modules totalling 32 units and 64 contact hours, classified by cognitive demand via the revised Bloom taxonomy](six-module-bloom-classified-lab-sequence.md)

## Examples
-

## Key Sources
- C. Srinivas, E.E. Firat, R. S. Laramee, A. P. Joshi. (2025). Mastery Learning Improves Performance on Complex Tasks on PCP Literacy Test. https://arxiv.org/abs/2506.10164
