---
type: design
id: two-day-microcycle-hackathon-structure
title: "Two-day outreach structure: day one of mastery-learning microcycles, day two of a decomposed hackathon challenge competition"
description: "The event's grain structure pairs a first day of lectures each followed by a formative assessment with \"a series of microcycles, in the sense of mastery-based learning\", and a second day in which students tackle real-..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: fahimeh-bayeh-2026
    resource: "https://arxiv.org/abs/2604.24995"
    title: "Fahimeh Bayeh, Linh Dinh, Dongho Lee, Scott Wesley. (2026). Bridging the Quantum Divide: A Learning-Centric Quantum Hackathon for Underrepresented Students (Extended Version). arXiv preprint. https://arxiv.org/abs/2604.24995"
    author: Fahimeh Bayeh, Linh Dinh, Dongho Lee, Scott Wesley
---

# Two-day outreach structure: day one of mastery-learning microcycles, day two of a decomposed hackathon challenge competition

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The event's grain structure pairs a first day of lectures each followed by a formative assessment with "a series of microcycles, in the sense of mastery-based learning", and a second day in which students tackle real-world problems. The competition was organized into three modules (quantum communication, quantum devices, quantum optimization), where "Each module consisted of one or more challenges, which in turn consisted of several objectives" stated as OITT sentences and graded pass/fail against specifications, with a breadth requirement of one challenge per module and optional advanced objectives.

## Design Implications

### Context
#### Requirements
- Lecture content must be a prerequisite for the hackathon challenges, and problems must be adequately decomposed into sizable chunks to be tractable after one day of lessons.
#### Constraints
- The authors found two days were not enough: there was more material presented than time given to digest it, and only one day was available for participants to get acquainted before team formation.

### Target Learners
- high school students new to quantum computing, including those from underrepresented groups

### Learning Goals
- understanding single-qubit operations, teleportation, and applying quantum computing to real-world problems

### Claims
- 

## Patterns Used
- [Gamified Team Competition](../patterns/gamified-team-competition.md): structuring the event as a competition in which day-one lectures brief the content, teams form, and day two runs sequenced challenge rounds (modules of pass/fail-graded objectives with breadth requirements) aligned to the taught content

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lecture** (instruct): no wiki element named. Attend day-one lectures on the quantum computing content needed for the challenges.
2. **Formative assessment** (assess): [Formative Assessment](../elements/formative-assessment.md). Complete an assessment after each lecture, repeating lecture-assessment microcycles until mastery.
3. **Team formation** (prepare): no wiki element named. Get acquainted with other participants and form teams before the hackathon.
4. **Hackathon challenges** (apply): no wiki element named. Tackle decomposed real-world challenges organized into modules with stated objectives.
5. **Pass/fail grading** (grade): [Assess performance](../elements/assess-performance.md). Have challenge objectives and solutions graded pass/fail against specifications.

## Principles Applied
- [Chunking](../principles/chunking.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Fahimeh Bayeh, Linh Dinh, Dongho Lee, Scott Wesley. (2026). Bridging the Quantum Divide: A Learning-Centric Quantum Hackathon for Underrepresented Students (Extended Version). arXiv preprint. https://arxiv.org/abs/2604.24995
