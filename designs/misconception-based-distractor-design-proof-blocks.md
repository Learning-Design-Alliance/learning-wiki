---
type: design
id: misconception-based-distractor-design-proof-blocks
title: Misconception-based distractor design for proof-by-induction block problems
description: "The article enumerates the misconception categories its distractors embody: conflating the inductive hypothesis with the proof goal or failing to bound it, incorrectly identifying base cases, failing to adequately pro..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: seth-poulsen-2023
    resource: "https://arxiv.org/abs/2311.00792"
    title: "Seth Poulsen, Hongxuan Chen, Yael Gertner, Benjamin Cosman, Matthew West, and Geoffrey L. Herman. (2023). Measuring the Impact of Distractors on Student Learning Gains while Using Proof Blocks. https://arxiv.org/abs/2311.00792"
    author: Seth Poulsen, Hongxuan Chen, Yael Gertner, Benjamin Cosman, Matthew West, and Geoffrey L. Herman
---

# Misconception-based distractor design for proof-by-induction block problems

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article enumerates the misconception categories its distractors embody: conflating the inductive hypothesis with the proof goal or failing to bound it, incorrectly identifying base cases, failing to adequately prove base cases, and failure to understand what it means to apply the inductive hypothesis in context. Distractors were shown "visually paired with the corresponding correct line", and selecting one triggered targeted feedback explaining the misconception.

## Design Implications

### Context
#### Requirements
- Distractors must be based on documented common student misconceptions from prior research or instructor experience, and be paired with targeted feedback.
#### Constraints
- Designed and evaluated only for proof by induction in an undergraduate discrete mathematics context.

### Target Learners
- undergraduate computer science students learning proof by induction

### Learning Goals
- writing correct proofs by mathematical induction

### Claims
- Proof Blocks Distractor Learning Activity [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Assemble the proof** (practice): no wiki element named. Build a proof by induction from blocks whose distractor lines embody documented misconceptions.
2. **Misconception feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Selecting a distractor triggers targeted feedback explaining the misconception it embodies.

## Related Designs
- 

## Examples
-

## Key Sources
- Seth Poulsen, Hongxuan Chen, Yael Gertner, Benjamin Cosman, Matthew West, and Geoffrey L. Herman. (2023). Measuring the Impact of Distractors on Student Learning Gains while Using Proof Blocks. https://arxiv.org/abs/2311.00792
