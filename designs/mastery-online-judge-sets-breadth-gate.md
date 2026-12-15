---
type: design
id: mastery-online-judge-sets-breadth-gate
title: Mastery-oriented online-judge problem sets with a breadth gate
description: "CP1's assessment core is twelve weekly online-judge problem sets of four problems each, dichotomously scored against hidden correctness, time, and memory tests, with unlimited resubmission before the deadline so faile..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: ethan-dickey-2026
    resource: "https://arxiv.org/abs/2609.26139"
    title: "Ethan Dickey. (2026). Removing the Competition from Introductory Competitive Programming: A Backward-Designed, Mastery-Oriented Curriculum Sequence. arXiv. https://arxiv.org/abs/2609.26139"
    author: Ethan Dickey
---

# Mastery-oriented online-judge problem sets with a breadth gate

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
CP1's assessment core is twelve weekly online-judge problem sets of four problems each, dichotomously scored against hidden correctness, time, and memory tests, with unlimited resubmission before the deadline so failed attempts do not reduce the grade. The article states "CP1 uses twelve weekly problem sets with four problems each, for 48 possible accepted solutions". A breadth gate requires accepted problems across nearly all sets, preventing strategic narrowing, and weekly sets follow a deliberate progression from entry problem to transfer and optional stretch problems.

## Design Implications

### Context
#### Requirements
- Judge acceptance is treated as necessary but insufficient evidence for the full construct, so it must be paired with oral interviews and other evidence forms.
#### Constraints
- The article notes verdict-driven work can become unprincipled trial and error, hidden tests can obscure whether a defect is conceptual or local, and binary scoring cannot distinguish elegant solutions from copied or brittle code.

### Target Learners
- undergraduate students in a large-enrollment (~90–100 student) introductory competitive programming course

### Learning Goals
- broad algorithmic repertoire across topics
- correct and efficient implementation
- distributed goal-directed practice with feedback

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Entry problem** (Warm-up): no wiki element named. Start each weekly set with an entry problem that builds fluency on the week's topic.
2. **Transfer problem** (Apply): [Performance-Based Assessment](../elements/performance-based-assessment.md). Solve judge problems that transfer the week's algorithmic repertoire to correct and efficient implementations.
3. **Optional stretch** (Extend): no wiki element named. Attempt the optional stretch problems at the end of the set for added challenge.
4. **Resubmit against the judge** (Iterate): [Immediate Feedback](../elements/immediate-feedback.md). Resubmit solutions as many times as needed before the deadline, using hidden-test verdicts without grade penalty.
5. **Breadth gate** (Gate): no wiki element named. Earn accepted problems across nearly all sets to satisfy the breadth requirement.
6. **Oral interview** (Verify): [Assess performance](../elements/assess-performance.md). Defend one's solutions in an oral interview so judge acceptance is paired with other evidence.

## Related Designs
- 

## Examples
-

## Key Sources
- Ethan Dickey. (2026). Removing the Competition from Introductory Competitive Programming: A Backward-Designed, Mastery-Oriented Curriculum Sequence. arXiv. https://arxiv.org/abs/2609.26139
