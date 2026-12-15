---
type: design
id: two-stage-block-quantum-practical
title: "Two-stage intensive block course: worksheet phase followed by a group simulator-building project phase"
description: The practical is delivered as an intensive seven-day block in two stages.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: florian-krötz-2025
    resource: "https://arxiv.org/abs/2511.17218"
    title: "Florian Krötz, Xiao-Ting Michelle To, Korbinian Staudacher, Dieter Kranzlmüller. (2025). Teaching quantum computing to computer science students: Review of a hands-on quantum circuit simulation practical. arXiv preprint. https://arxiv.org/abs/2511.17218"
    author: Florian Krötz, Xiao-Ting Michelle To, Korbinian Staudacher, Dieter Kranzlmüller
---

# Two-stage intensive block course: worksheet phase followed by a group simulator-building project phase

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The practical is delivered as an intensive seven-day block in two stages. In the worksheet phase, students work through six worksheets (one recap plus one per simulation method, roughly half a day each, three days total); in the project phase, groups of two or three choose one simulation method and implement and optimize their own simulator in a language of their choice. The block format "encourages a deeper immersion into the quantum circuit simulation topic and allows students to complete more ambitious projects within a condensed time frame".

## Design Implications

### Context
#### Requirements
- Students need prior completion of an introductory quantum computing lecture, since the practical builds on the lecture rather than replacing it.
#### Constraints
- The course targets graduate students with prior knowledge of quantum computing basics; worksheets 4 and 5 (stabilizer formalism, MPS) are pen-and-paper only.

### Target Learners
- graduate computer science students who completed an introductory quantum computing lecture

### Learning Goals
- in-depth understanding of superposition, entanglement, and noise effects
- ability to choose an appropriate quantum circuit simulation method

### Claims
- Quantum Practical Rated 1 5 Both Years [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Recap worksheet** (reactivate prior knowledge): no wiki element named. Students work through a recap worksheet revisiting material from the introductory quantum computing lecture.
2. **Method worksheets** (practice each method): [Practice](../elements/practice.md). Students work through one worksheet per simulation method, including pen-and-paper stabilizer and MPS worksheets.
3. **Choose a method** (select project focus): no wiki element named. Groups of two or three pick which simulation method their project will implement.
4. **Simulator project** (build and optimize): [Application of Knowledge](../elements/application-of-knowledge.md). Groups implement and optimize their own simulator in a language of their choice.

## Related Designs
- 

## Examples
-

## Key Sources
- Florian Krötz, Xiao-Ting Michelle To, Korbinian Staudacher, Dieter Kranzlmüller. (2025). Teaching quantum computing to computer science students: Review of a hands-on quantum circuit simulation practical. arXiv preprint. https://arxiv.org/abs/2511.17218
