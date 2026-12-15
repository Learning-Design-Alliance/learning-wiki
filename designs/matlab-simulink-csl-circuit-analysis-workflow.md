---
type: design
id: matlab-simulink-csl-circuit-analysis-workflow
title: MATLAB Simulink-based CSL workflow with tiered assignments and Google Classroom video submissions
description: "A computer simulation-based learning implementation for an electric circuit analysis course in which students study circuits with \"MATLAB® – a computer simulation program for engineering\" and upload recorded presentat..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: thaweesak-trongtirakul-2022
    resource: "https://ieeexplore.ieee.org"
    title: "Thaweesak Trongtirakul, Kamonnit Pusorn, Umpaporn Peerawanichkul. (2022). Computer Simulation-Based Learning: Student Self-Efficacy During COVID-19 Outbreak. 2022 International STEM Education Conference (iSTEM-Ed 2022). https://ieeexplore.ieee.org"
    author: Thaweesak Trongtirakul, Kamonnit Pusorn, Umpaporn Peerawanichkul
---

# MATLAB Simulink-based CSL workflow with tiered assignments and Google Classroom video submissions

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A computer simulation-based learning implementation for an electric circuit analysis course in which students study circuits with "MATLAB® – a computer simulation program for engineering" and upload recorded presentation videos to "Google Classroom, a learning platform that aims to simplify creating, distributing, and scoring assignments." Performance-based assignments were designed weekly by the course lecturer; week 1 assignments were randomly chosen at the same difficulty level, and thereafter students who made at least the least score could choose among three difficulty levels (Normal, Difficult, Very Difficult) illustrated by D.C. circuits with independent and dependent sources. Weekly analytical mistakes were discussed with the class.

## Design Implications

### Context
#### Requirements
- Students must upload a recorded PowerPoint presentation video to Google Classroom each week
- Assignments must be available in three difficulty levels with different score levels
- The course lecturer must tailor the video content and discuss circuit analytical mistakes with the class each week
#### Constraints
- The study describes this workflow for a first-year electrical engineering course at a single institution (RMUTP) during the COVID-19 shutdown

### Target Learners
- first-year undergraduate electrical engineering students

### Learning Goals
- electric circuit analysis skills in MATLAB Simulink
- self-efficacy in circuit analysis assessment

### Claims
- [Csl Weekly Scores Exceed Longterm Average Week6](../claims/csl-weekly-scores-exceed-longterm-average-week6.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pick difficulty tier** (choose level): [Adaptive Mastery Learning](../elements/adaptive-mastery-learning.md). After week 1, choose among Normal, Difficult, or Very Difficult circuit assignments once scoring at least the least score.
2. **Simulate the circuit** (practice): [Simulation](../elements/simulation.md). Tackle the week's performance-based assignment by studying the D.C. circuit in MATLAB Simulink.
3. **Upload video presentation** (submit): [Submission](../elements/submission.md). Record a PowerPoint presentation of the week's work and upload it to Google Classroom.
4. **Score the week** (assess): [Assess performance](../elements/assess-performance.md). Earn a weekly score at the chosen tier's score level that gates the next tier choice.
5. **Discuss mistakes** (discuss): [Class Discussion](../elements/class-discussion.md). Join the lecturer's weekly class discussion of that week's circuit analytical mistakes.

## Related Designs
- 

## Examples
-

## Key Sources
- Thaweesak Trongtirakul, Kamonnit Pusorn, Umpaporn Peerawanichkul. (2022). Computer Simulation-Based Learning: Student Self-Efficacy During COVID-19 Outbreak. 2022 International STEM Education Conference (iSTEM-Ed 2022). https://ieeexplore.ieee.org
