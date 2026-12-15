---
type: design
id: exam-aligned-blended-three-phase-design
title: Examination-aligned blended course design with pre-class, in-class, and post-class online-offline integration
description: A course-level design pattern in which online resources (courseware library, micro-lessons, case library, knowledge graph, mind maps, and a 1,000-item exercise bank) are deployed across three phases.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: zhang-siyu-et-al-2026
    resource: "https://doi.org/10.1371/journal.pone.0346793"
    title: "Zhang Siyu et al. (2026). A comparative analysis of academic outcomes in blended versus traditional instructional approaches: An examination within the context of the National Medical Licensing Examination. PLoS One. https://doi.org/10.1371/journal.pone.0346793"
    author: Zhang Siyu et al
---

# Examination-aligned blended course design with pre-class, in-class, and post-class online-offline integration

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A course-level design pattern in which online resources (courseware library, micro-lessons, case library, knowledge graph, mind maps, and a 1,000-item exercise bank) are deployed across three phases. One week before class educators upload videos, courseware, case analyses, and practice questions; in class the instructor elucidates critical examination components using knowledge graphs and mind maps with case-based discussion; after class students work replicated examination questions. The design aligns the pathophysiology syllabus with the National Medical Licensing Examination syllabus and integrates actual past examination questions into chapter tests.

## Design Implications

### Context
#### Requirements
- A curated online resource system on platforms such as Xuetangyun and Youmuke
- A syllabus revised against the National Medical Licensing Examination outline
- Instructor time to compile past examination questions aligned to knowledge domains
#### Constraints
- Implemented at a single medical college in the subject of pathophysiology; the authors state results may not generalize to other institutions or subjects

### Target Learners
- Undergraduate medical students preparing for the National Medical Licensing Examination

### Learning Goals
- Preparation for licensing examination question formats
- Consolidation of pathophysiology core concepts

### Claims
- 

## Patterns Used
- [Blended Learning](../patterns/blended-learning.md): assigns each course part to its mode — pre-class videos, courseware and case materials online, in-class time on instructor-led explanation and case discussion, post-class online exam-question practice — as a course-level online-offline integration policy

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class study** (prepare): [Pre-Class Preparation](../elements/pre-class-preparation.md). Learners study the videos, courseware, case analyses, and practice questions educators upload one week before class.
2. **In-class explanation** (explain): [Concept Map](../elements/concept-map.md). The instructor elucidates critical examination components using knowledge graphs and mind maps.
3. **Case-based discussion** (discuss): [Case-Based Learning](../elements/case-based-learning.md). Learners discuss cases tied to the critical examination components in class.
4. **Post-class exam practice** (practice): [Practice Testing](../elements/practice-testing.md). Students work replicated examination questions after class.
5. **Chapter tests** (assess): [Summative Assessment](../elements/summative-assessment.md). Learners sit chapter tests that integrate actual past examination questions.

## Related Designs

- [Four-stage 135-minute flipped ECG unit structure with pre-class micro-videos and group work](flipped-ecg-unit-four-stage-structure.md)

## Examples
-

## Key Sources
- Zhang Siyu et al. (2026). A comparative analysis of academic outcomes in blended versus traditional instructional approaches: An examination within the context of the National Medical Licensing Examination. PLoS One. https://doi.org/10.1371/journal.pone.0346793
