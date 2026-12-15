---
type: design
id: cognitive-conflict-theory-distractors-proof-blocks
title: Cognitive conflict account of learning from misconception-based distractor lines
description: "The article's rationale for distractors is cognitive conflict: distractor lines tied to common misconceptions about proof by induction should make students \"experience a state of cognitive conflict\", resolved when the..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-25
sources:
  - id: seth-poulsen-2023
    resource: "https://arxiv.org/abs/2311.00792"
    title: "Seth Poulsen, Hongxuan Chen, Yael Gertner, Benjamin Cosman, Matthew West, and Geoffrey L. Herman. (2023). Measuring the Impact of Distractors on Student Learning Gains while Using Proof Blocks. https://arxiv.org/abs/2311.00792"
    author: Seth Poulsen, Hongxuan Chen, Yael Gertner, Benjamin Cosman, Matthew West, and Geoffrey L. Herman
---

# Cognitive conflict account of learning from misconception-based distractor lines

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article's rationale for distractors is cognitive conflict: distractor lines tied to common misconceptions about proof by induction should make students "experience a state of cognitive conflict", resolved when they figure out or are told which proof line is correct, helping them assimilate the knowledge. The article reports this account had not previously been applied to learning to write proofs.

## Design Implications

### Context
#### Requirements
- Distractor lines must relate to documented common student misconceptions, and selecting a distractor must produce targeted feedback explaining why it is incorrect.
#### Constraints
- In the article's own randomized experiment, the predicted learning benefit of distractors over no distractors was not statistically significant.

### Target Learners
- undergraduate computer science students in a discrete mathematics course

### Learning Goals
- writing mathematical proofs by induction

### Claims
- [Proof Blocks Distractors No Significant Gain](../claims/proof-blocks-distractors-no-significant-gain.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Write the proof** (practice): no wiki element named. Writes a proof by induction, choosing among proof lines.
2. **Hit a distractor** (provoke conflict): [Cognitive Conflict](../elements/cognitive-conflict.md). Selects a distractor line tied to a common misconception and experiences cognitive conflict.
3. **Targeted feedback** (correct): [Provide Feedback](../elements/provide-feedback.md). Gets targeted feedback explaining why the selected distractor line is incorrect.
4. **Resolve and assimilate** (consolidate): no wiki element named. Figures out or is told which proof line is correct, assimilating the knowledge.

## Related Designs
- 

## Examples
-

## Key Sources
- Seth Poulsen, Hongxuan Chen, Yael Gertner, Benjamin Cosman, Matthew West, and Geoffrey L. Herman. (2023). Measuring the Impact of Distractors on Student Learning Gains while Using Proof Blocks. https://arxiv.org/abs/2311.00792
