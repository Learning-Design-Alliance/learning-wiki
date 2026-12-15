---
type: design
id: openhpi-quantum-channel-nine-course-curriculum
title: OpenHPI quantum channel with a nine-course MOOC curriculum on quantum computing
description: A dedicated channel on the OpenHPI platform, established in 2022, hosting free MOOCs on quantum computing.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: gerhard-hellstern-2024
    resource: "https://arxiv.org/abs/2404.07241"
    title: "Gerhard Hellstern, Jörg Hettel, Bettina Just. (2024). Introducing Quantum Information and Computation to a Broader Audience with MOOCs at OpenHPI. arXiv preprint. https://arxiv.org/abs/2404.07241"
    author: Gerhard Hellstern, Jörg Hettel, Bettina Just
---

# OpenHPI quantum channel with a nine-course MOOC curriculum on quantum computing

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A dedicated channel on the OpenHPI platform, established in 2022, hosting free MOOCs on quantum computing. The kernel is an introductory curriculum of nine interconnected MOOCs developed from June 2022 to July 2023, surrounded by six additional specialized independent courses. The article states: "In 2022, a dedicated channel for quantum computing was established on OpenHPI (https://open.hpi.de/channels/quantum). The channel features 15 MOOCs addressing various aspects of quantum computing." Each MOOC comprises about 20 concise videos, 10 self-tests, and one final examination test within a two-week timeframe.

## Design Implications

### Context
#### Requirements
- A MOOC platform supporting videos, self-tests, a moderated forum, and a one-attempt final exam within a defined timeframe.
#### Constraints
- After the timeframe ends, forums are closed and the final exam can no longer be taken; self-learners can only attend non-interactively.

### Target Learners
- Adult learners with little prior knowledge, including IT professionals, educators, and retirees

### Learning Goals
- Introductory quantum computing competences, mostly at Awareness (A1) and sometimes Literacy (A2) level of the European Competence Framework for Quantum Technologies

### Claims
- 

## Patterns Used
- [Massive Open Online Course (MOOC)](../patterns/massive-open-online-course.md): running each quantum computing course as a free, open MOOC whose short video segments, self-tests and one-attempt final exam let self-directed adult learners study at scale without individual teacher support

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introductory curriculum** (orient): no wiki element named. Work through the kernel of nine interconnected introductory MOOCs on the quantum channel.
2. **Watch videos** (instruct): no wiki element named. Watch about 20 concise videos per MOOC.
3. **Self-tests** (practice): [Quizzes](../elements/quizzes.md). Complete 10 self-tests per MOOC during the two-week window.
4. **Forum** (discuss): [Communication Channels](../elements/communication-channels.md). Ask questions and discuss in the moderated forum while the course runs.
5. **Final exam** (assess): [Final Exam](../elements/final-exam.md). Sit the one-attempt final examination before the timeframe ends.
6. **Specialized courses** (extend): no wiki element named. Continue with six additional specialized independent courses on the channel.

## Related Designs
- 

## Examples
-

## Key Sources
- Gerhard Hellstern, Jörg Hettel, Bettina Just. (2024). Introducing Quantum Information and Computation to a Broader Audience with MOOCs at OpenHPI. arXiv preprint. https://arxiv.org/abs/2404.07241
