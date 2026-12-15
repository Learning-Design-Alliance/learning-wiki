---
type: design
id: four-part-adversarial-qkd-project-structure
title: Four-part adversarial QKD project structure progressing from ideal to practical to adversarial
description: "A reusable project sequence: individual ideal implementation, group implementation with nonidealities, adversarial Eve development against an anonymous peer group, and a mini-symposium presentation."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: brian-r-la-cour-2025
    resource: "https://arxiv.org/abs/2507.13389"
    title: "Brian R. La Cour, Noah A. Davis. (2025). An Adversarial Quantum Key Distribution Project. arXiv. https://arxiv.org/abs/2507.13389"
    author: Brian R. La Cour, Noah A. Davis
---

# Four-part adversarial QKD project structure progressing from ideal to practical to adversarial

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A reusable project sequence: individual ideal implementation, group implementation with nonidealities, adversarial Eve development against an anonymous peer group, and a mini-symposium presentation. Each group's Alice-and-Bob protocol "is anonymized and given to another, random group to act as an attacking eavesdropper, Eve." Presentations use a mini-symposium format with a one-minute Q&A that encourages peer engagement.

## Design Implications

### Context
#### Requirements
- Groups must not complete their Eve code while developing Alice and Bob; the final code should have Eve removed
#### Constraints
- Prior introduction to QKD and the BB84 protocol is needed; the practical part prioritizes clarity of code over efficiency

### Target Learners
- high school students
- first-year undergraduates

### Learning Goals
- understand practical QKD including security checking and eavesdropping detection
- develop programming, teamwork, and presentation skills

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Individual ideal implementation** (build): [Practice](../elements/practice.md). Each learner individually implements an ideal version of the QKD protocol.
2. **Group practical implementation** (extend): [Practice](../elements/practice.md). Groups implement the protocol with nonidealities, prioritizing clarity of code over efficiency.
3. **Adversarial Eve development** (attack): [Role-Playing](../elements/role-playing.md). Each group develops Eve code to attack another random group's anonymized Alice-and-Bob protocol.
4. **Mini-symposium presentation** (present): [Performance-Based Assessment](../elements/performance-based-assessment.md). Groups present their work in a mini-symposium with a one-minute Q&A.

## Related Designs
- 

## Examples
-

## Key Sources
- Brian R. La Cour, Noah A. Davis. (2025). An Adversarial Quantum Key Distribution Project. arXiv. https://arxiv.org/abs/2507.13389
