---
type: design
id: interleaved-lectures-labs-project-quantum-chapter
title: Interleaving lectures with lab classes and a practical project in a compact course-chapter
description: "The course-chapter organizes two weeks of study so that lectures, interactive problem-solving, lab work and a practical project are tightly coupled: each week includes 4 hours of lectures and 3 hours of lab classes pl..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: leonel-sousa-2023
    resource: "https://arxiv.org/abs/2309.09093v1"
    title: "Leonel Sousa. (2023). A Course-chapter on Quantum Computing for Master's Students in Engineering. https://arxiv.org/abs/2309.09093v1"
    author: Leonel Sousa
---

# Interleaving lectures with lab classes and a practical project in a compact course-chapter

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The course-chapter organizes two weeks of study so that lectures, interactive problem-solving, lab work and a practical project are tightly coupled: each week includes 4 hours of lectures and 3 hours of lab classes plus autonomous work, and the last two weeks are devoted to the quantum chapter with a guided first lab and autonomous project work afterwards. The author reports that "interleaving lectures with lab classes and practical projects, in a very synchronous way, have motivated students for studying and learning the main topics". The pattern pairs guided instruction with hands-on simulator work and independent study within a 56-hour workload.

## Design Implications

### Context
#### Requirements
- 14 hours of contact with teachers and 42 hours of autonomous work within the two-week chapter
- a first guided lab class introducing projects, materials and simulators before autonomous project work
#### Constraints
- designed for a two-week chapter inside a 7-week, 6-ECTS elective course in an ECE MSc program

### Target Learners
- Engineering graduate students (MSc in Electrical and Computer Engineering)

### Learning Goals
- identify quantum gates and analyze quantum circuits
- design quantum algorithms
- design and simulate circuits for quantum computation
- understand the limits of quantum technology and quantum systems

### Claims
- [Quantum Chapter Enrollment Increase 24 Percent](../claims/quantum-chapter-enrollment-increase-24-percent.md) [+M]
- [Quantum Chapter Approval Grades Ratings](../claims/quantum-chapter-approval-grades-ratings.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lectures** (present content): [Lectures](../elements/lectures.md). Attend 4 hours of lectures each week on the quantum topics.
2. **Interactive problem-solving** (apply knowledge): [In-Class Activities](../elements/in-class-activities.md). Solve problems interactively in tight coupling with the lectures.
3. **Guided first lab** (scaffold practice): [Guided Practice](../elements/guided-practice.md). Get introduced to projects, materials and simulators in a guided lab class.
4. **Lab classes** (hands-on practice): [Simulation](../elements/simulation.md). Work hands-on with simulators in weekly 3-hour lab classes.
5. **Autonomous project work** (independent application): [Independent Study](../elements/independent-study.md). Carry out the practical project autonomously after the guided lab.

## Principles Applied
- [Interleaving](../principles/interleaving.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Leonel Sousa. (2023). A Course-chapter on Quantum Computing for Master's Students in Engineering. https://arxiv.org/abs/2309.09093v1
