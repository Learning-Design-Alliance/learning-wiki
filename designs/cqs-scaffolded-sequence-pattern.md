---
type: design
id: cqs-scaffolded-sequence-pattern
title: "Clicker question sequence design: scaffolded validated questions building on each other with whole-class discussion"
description: A lesson-level instructional pattern in which research-validated multiple-choice questions are sequenced so that they build on each other and systematically target a coherent set of learning goals derived from common...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: hu-2022
    resource: "https://arxiv.org/abs/2211.01978"
    title: "Hu, P., Li, Y., & Singh, C. (2022). Challenges in addressing student difficulties with measurement uncertainty of two-state quantum systems using a multiple-choice question sequence in online and in-person classes. https://arxiv.org/abs/2211.01978"
    author: "Hu, P., Li, Y., & Singh, C"
---

# Clicker question sequence design: scaffolded validated questions building on each other with whole-class discussion

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A lesson-level instructional pattern in which research-validated multiple-choice questions are sequenced so that they build on each other and systematically target a coherent set of learning goals derived from common student difficulties. The article notes that "since the CQS questions build on each other, they typically take less time to complete than if the questions were not part of a sequence." After each vote the instructor displays results and leads a full class discussion, providing immediate feedback and scaffolding. The pattern was applied to measurement uncertainty in two-state quantum systems in a junior-/senior-level QM course.

## Design Implications

### Context
#### Requirements
- Questions validated through iterative review and think-aloud interviews to minimize unintended interpretations
- Coverage prioritized toward conceptual knowledge and common difficulties, avoiding burdensome calculations to fit allotted class time
- A response system and instructor-led discussion after each question
#### Constraints
- The Peer Instruction small-group discussion component was largely forgone in the online administration due to difficulty adapting it
- Complex multiple-choice formats may increase student cognitive load, though the authors and others have used them for parsimony across multiple facets of a concept

### Target Learners
- upper-level undergraduate physics students in quantum mechanics courses

### Learning Goals
- understanding measurement uncertainty, well-defined observables, and compatible vs. incompatible observables in two-state quantum systems

### Claims
- [Cqs Improves Measurement Uncertainty Posttest](../claims/cqs-improves-measurement-uncertainty-posttest.md) [+M]
- [S2 Scaffolding Improved Q5E](../claims/s2-scaffolding-improved-q5e.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Vote on clicker question** (respond): [ConcepTest](../elements/conceptest.md). Answers a research-validated multiple-choice question targeting a common difficulty and casts a vote.
2. **Whole-class discussion** (discuss): [Class Discussion](../elements/class-discussion.md). Sees the vote results and joins the instructor-led class discussion that supplies immediate feedback and scaffolding.
3. **Next scaffolded question** (progress): [Structured Questioning](../elements/structured-questioning.md). Moves on to the next question in the sequence, which builds on the one just discussed.

## Principles Applied
- [Sequencing](../principles/sequencing.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Hu, P., Li, Y., & Singh, C. (2022). Challenges in addressing student difficulties with measurement uncertainty of two-state quantum systems using a multiple-choice question sequence in online and in-person classes. https://arxiv.org/abs/2211.01978. [doi:10.1088/1361-6404/ac9ba3](https://doi.org/10.1088/1361-6404/ac9ba3)
