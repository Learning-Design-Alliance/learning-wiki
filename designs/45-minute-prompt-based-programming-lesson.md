---
type: design
id: 45-minute-prompt-based-programming-lesson
title: 45-minute prompt-based programming lesson with guided practice for end-user programmers
description: A lightweight lesson integrating selected CS1/CS2 concepts (function structure, data transformation, edge cases) with LLM prompting strategies, designed via backward design to fit a single class period.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: keith-tran-2026
    resource: "https://arxiv.org/abs/2606.30547"
    title: "Keith Tran, Samiha Marwan, and Thomas Price. (2026). Teaching Prompt-Based Programming with LLMs: A 45-Minute Lesson with Guided Practice for End-User Programmers. https://arxiv.org/abs/2606.30547"
    author: Keith Tran, Samiha Marwan, and Thomas Price
---

# 45-minute prompt-based programming lesson with guided practice for end-user programmers

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A lightweight lesson integrating selected CS1/CS2 concepts (function structure, data transformation, edge cases) with LLM prompting strategies, designed via backward design to fit a single class period. It consisted of "5 short sections (˜5 minutes each)", one per learning objective, each followed by active learning activities including live demonstrations and 3 Promptly problems with automated feedback. All instructional materials are publicly available, and the lesson requires no prior CS background.

## Design Implications

### Context
#### Requirements
- Delivered as a single 45-minute class period with lecture, slides, and Promptly practice problems with automated feedback
- No prior CS background required for learners
#### Constraints
- Focused exclusively on prompting skills, with no instruction in Python syntax or code comprehension
- Designed for end-user programmers such as first-year engineering students

### Target Learners
- end-user programmers
- first-year engineering students without formal CS coursework

### Learning Goals
- specifying computational goals to LLMs
- prompt construction and debugging

### Claims
- [Brief Prompting Lesson Modest Performance Gains](../claims/brief-prompting-lesson-modest-performance-gains.md) [+M]
- [Prompting Lesson Raises Self Efficacy](../claims/prompting-lesson-raises-self-efficacy.md) [+M]

## Patterns Used
- [Interactive Video Lecture](../patterns/interactive-video-lecture.md): structuring the 45-minute session as five short (~5 min) lecture segments, each followed by an active application activity (live demos and Promptly problems) with immediate automated feedback, adapting the segmented-present-then-practice-with-feedback cycle from recorded video to live mini-lectures

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Mini-lecture segment** (present): [Direct instruction](../elements/direct-instruction.md). In each of the lesson's five sections, hears a short (~5 minute) lecture segment on one learning objective.
2. **Live demonstration** (model): [Demonstration](../elements/demonstration.md). Watches live demonstrations of the prompting strategies for that objective.
3. **Promptly problems** (practice): [Practice](../elements/practice.md). Solves 3 Promptly practice problems applying the objective just covered.
4. **Automated feedback** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Receives immediate automated feedback on each problem attempt before the next section begins.

## Related Designs
- 

## Examples
-

## Key Sources
- Keith Tran, Samiha Marwan, and Thomas Price. (2026). Teaching Prompt-Based Programming with LLMs: A 45-Minute Lesson with Guided Practice for End-User Programmers. https://arxiv.org/abs/2606.30547
