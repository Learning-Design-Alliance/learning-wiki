---
type: design
id: online-clinical-skills-platform-video-feedback
title: Online clinical skills course platform with interactive video feedback
description: A website constructed for the clinical skills course as a teaching resource database containing course wares, videos, platforms for interactive operation, and online practice and examinations.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: wen-y-2023
    resource: "https://doi.org/10.1136/bmjopen-2022-069782"
    title: "Wen Y, Ruan M, Gong J, Peng M, Wang Z, Xia W, Liu X, Yang G. (2023). Motivational simulated teaching of clinical skills using formative assessment methods for medical undergraduate students: between-group evaluation of a simulated course in a Chinese medical college. BMJ Open. https://doi.org/10.1136/bmjopen-2022-069782"
    author: Wen Y, Ruan M, Gong J, Peng M, Wang Z, Xia W, Liu X, Yang G
---

# Online clinical skills course platform with interactive video feedback

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A website constructed for the clinical skills course as a teaching resource database containing course wares, videos, platforms for interactive operation, and online practice and examinations. Its interactive video feedback feature lets students 'submit video assignments after class and obtain feedback from the instructor', who grades each video against a unified scoring rubric and provides detailed comments.

## Design Implications

### Context
#### Requirements
- Students upload video assignments within 2 weeks after group practice
- A unified scoring rubric used by the instructor to grade uploaded videos
#### Constraints
- 

### Target Learners
- fourth-year undergraduate medical students in a 5-year clinical medical programme

### Learning Goals
- self-study of clinical skills theory
- improvement of clinical skill procedures through instructor feedback

### Claims
- 

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): the platform runs the learn–practice–prove arc for hands-on clinical skills: students self-study skills theory via the online courseware, rehearse in group practice, then submit video performances within two weeks that the instructor assesses against a unified scoring rubric with detailed feedback

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Self-study theory** (learn): no wiki element named. Students self-study clinical skills theory through the platform's online courseware.
2. **Group practice** (rehearse): [Practice](../elements/practice.md). Learners rehearse the hands-on clinical skill procedures in group practice.
3. **Video submission** (prove): [Submission](../elements/submission.md). Students upload video recordings of their skill performances within two weeks after group practice.
4. **Rubric grading** (assess): [Assess performance](../elements/assess-performance.md). The instructor grades each uploaded video against a unified scoring rubric.
5. **Detailed feedback** (refine): [Feedback](../elements/feedback.md). Students obtain the instructor's detailed comments to improve their clinical skill procedures.

## Related Designs
- [Feedback Centric Multisource Clinical Skills Curriculum](feedback-centric-multisource-clinical-skills-curriculum.md)

## Examples
-

## Key Sources
- Wen Y, Ruan M, Gong J, Peng M, Wang Z, Xia W, Liu X, Yang G. (2023). Motivational simulated teaching of clinical skills using formative assessment methods for medical undergraduate students: between-group evaluation of a simulated course in a Chinese medical college. BMJ Open. https://doi.org/10.1136/bmjopen-2022-069782
