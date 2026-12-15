---
type: design
id: two-phase-cure-shared-then-owned
title: "Two-phase course-based research experience: shared protocol first, then student-owned projects"
description: "The article's research experience is designed in two phases within a regular course."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: lior-shamir-2020
    resource: "https://arxiv.org/abs/2003.10821"
    title: "Lior Shamir. (2020). Eliminating self-selection: Using data science for authentic undergraduate research in a first-year introductory course. https://arxiv.org/abs/2003.10821"
    author: Lior Shamir
---

# Two-phase course-based research experience: shared protocol first, then student-owned projects

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article's research experience is designed in two phases within a regular course. In the first phase "all students in the course work together on the same research, and follow the same research protocol with the same data", which scales without one-on-one attention and eases grading. In the second phase students "choose their own research problem and use the same data and same tools to make discoveries", providing ownership, which the article calls an important element of undergraduate research.

## Design Implications

### Context
#### Requirements
- All activities must take place as part of a course and scale to a large number of students
- Discovery-enabling software tools usable without strong programming skills or prior computer science knowledge
#### Constraints
- First-year students' level of preparation cannot be assumed, so the research must rely on existing computational tools and existing databases

### Target Learners
- first-semester undergraduate computer science students

### Learning Goals
- research methodology: defining a research problem, designing and testing solutions, basic statistical inference, criticizing results, and describing work in a research paper

### Claims
- Cures Discovery Word Length Party Difference [+M]
- [Cures Classification Accuracy 61 Percent](../claims/cures-classification-accuracy-61-percent.md) [+M]

## Patterns Used
- [Research-Integrated Teaching](../patterns/research-integrated-teaching.md): Sequencing the course so students first run a structured, shared research protocol together (guided research practice with the same data and tools) and then move to independently producing their own small original study by choosing their own research problem within that same data and toolset

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Shared research protocol** (Guides practice): [Guided Inquiry](../elements/guided-inquiry.md). All students in the course work together on the same research, following the same research protocol with the same data.
2. **Student-owned project** (Enacts ownership): [Question Formulation](../elements/question-formulation.md). Students choose their own research problem and use the same data and same tools to make discoveries.

## Related Designs

- [Split-semester CURE design: traditional instruction first half, authentic research investigation second half](split-semester-cure-lecture-then-research.md)

## Examples
-

## Key Sources
- Lior Shamir. (2020). Eliminating self-selection: Using data science for authentic undergraduate research in a first-year introductory course. https://arxiv.org/abs/2003.10821
