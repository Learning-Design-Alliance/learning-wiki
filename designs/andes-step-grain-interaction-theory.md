---
type: design
id: andes-step-grain-interaction-theory
title: "Step-grain interaction: feedback and hints on each derivation step rather than only on the final answer"
description: "The article's central account of Andes' pedagogical power is the grain size of interaction: students enter a whole derivation—drawing vectors, defining variables, writing equations—and Andes gives feedback after each..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: vanlehn-2005
    resource: "https://www.andes.pitt.edu"
    title: "VanLehn, K., Lynch, C., Schulze, K., Shapiro, J. A., Shelby, R., Taylor, L., Treacy, D., Weinstein, A., & Wintersgill, M. (2005). The Andes Physics Tutoring System: Lessons Learned. International Journal of Artificial Intelligence in Education, 15(3). https://www.andes.pitt.edu"
    author: "VanLehn, K., Lynch, C., Schulze, K., Shapiro, J. A., Shelby, R., Taylor, L., Treacy, D., Weinstein, A., & Wintersgill, M"
---

# Step-grain interaction: feedback and hints on each derivation step rather than only on the final answer

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article's central account of Andes' pedagogical power is the grain size of interaction: students enter a whole derivation—drawing vectors, defining variables, writing equations—and Andes gives feedback after each step, with What's Wrong and Next Step Help on request. The article states that 'the grain size of Andes’ interaction is a single step in solving the problem,' unlike typical tutors that interact only at the level of the answer.

## Design Implications

### Context
#### Requirements
- Students must enter multi-step derivations the system can assess step by step, rather than a single final answer.
#### Constraints
- The article notes that although the evaluations suggest Andes is effective, 'we do not know which of the many features listed below is responsible for its pedagogical power.'

### Target Learners
- introductory college physics students at the US Naval Academy

### Learning Goals
- solving physics problems through principled multi-step derivations

### Claims
- [Andes Homework Support Increases Learning](../claims/andes-homework-support-increases-learning.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter derivation** (produce): [Submission](../elements/submission.md). Enters a whole multi-step derivation—drawing vectors, defining variables, writing equations—for the system to assess step by step.
2. **Step-level feedback** (correct): [Immediate Feedback](../elements/immediate-feedback.md). Receives feedback after each step of the derivation rather than only on the final answer.
3. **Request help** (seek help): [Provide guidance](../elements/provide-guidance.md). Calls up What's Wrong and Next Step Help on request when stuck on a step.

## Related Designs
- 

## Examples
-

## Key Sources
- VanLehn, K., Lynch, C., Schulze, K., Shapiro, J. A., Shelby, R., Taylor, L., Treacy, D., Weinstein, A., & Wintersgill, M. (2005). The Andes Physics Tutoring System: Lessons Learned. International Journal of Artificial Intelligence in Education, 15(3). https://www.andes.pitt.edu. [doi:10.3233/irg-2005-15(3)02](https://doi.org/10.3233/irg-2005-15(3)02)
