---
type: design
id: at-home-video-analysis-lab-mooc-pattern
title: At-home laboratory cycle combining smartphone video capture, open-source motion tracking, computational modeling, peer evaluation of video lab reports
description: "YWYL implements a laboratory component in a MOOC without special equipment: every other week (five total labs) students capture video of real-world objects with smartphones, analyze motion with open-source tracking so..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: john-m-aiken-2013
    resource: "https://arxiv.org/abs/1307.2533"
    title: "John M. Aiken, Shih-Yin Lin, Scott S. Douglas, Edwin F. Greco, Brian D. Thoms, Michael F. Schatz and Marcos D. Caballero. (2013). The Initial State of Students Taking an Introductory Physics MOOC. https://arxiv.org/abs/1307.2533"
    author: John M. Aiken, Shih-Yin Lin, Scott S. Douglas, Edwin F. Greco, Brian D. Thoms, Michael F. Schatz and Marcos D. Caballero
---

# At-home laboratory cycle combining smartphone video capture, open-source motion tracking, computational modeling, peer evaluation of video lab reports

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
YWYL implements a laboratory component in a MOOC without special equipment: every other week (five total labs) students capture video of real-world objects with smartphones, analyze motion with open-source tracking software, build VPython computational models to compare with their observations, and submit approximately 5-minute video lab reports. In the following week each student is randomly assigned five peers' reports to evaluate with an instructor-developed rubric. The labs are borrowed directly from the on-campus mechanics course and account for 65% of the course score.

## Design Implications

### Context
#### Requirements
- Instructional videos introducing installation and use of the required software (motion tracking and VPython)
- TA-moderated online discussion forums as a proximal substitute for on-campus social interaction
#### Constraints
- Lacks a technical solution for deploying clicker questions effectively; students can simply skip embedded questions
- No common meeting environment, limiting Peer Instruction; no formal mechanism for the on-campus presentation sessions

### Target Learners
- MOOC students taking introductory calculus-based mechanics, including a special Georgia Tech physics section earning course credit

### Learning Goals
- Introductory mechanics content (Newton's laws, work and energy, rotational motion)
- Scientific practices such as making models, using computation, and comparing models and data

### Claims
- [Ywyl Participation Attenuation Labs](../claims/ywyl-participation-attenuation-labs.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Software onboarding** (prepare): [Pre-Class Video/Lecture](../elements/pre-class-videolecture.md). Watch instructional videos introducing installation and use of the required motion-tracking and VPython software.
2. **Capture motion video** (collect): [Experimentation](../elements/experimentation.md). Capture smartphone video of real-world objects as the empirical data for the at-home lab.
3. **Track the motion** (analyze): [Data Analysis](../elements/data-analysis.md). Analyze the captured motion with open-source tracking software.
4. **Build a VPython model** (model): [Simulation](../elements/simulation.md). Build VPython computational models to compare with their observations.
5. **Video lab report** (submit): [Submission](../elements/submission.md). Submit an approximately 5-minute video lab report at the biweekly lab checkpoint.
6. **Peer evaluation** (review): [Peer Review](../elements/peer-review.md). Evaluate five randomly assigned peers' reports with an instructor-developed rubric the following week.

## Related Designs
- Peer Teaching

## Examples
-

## Key Sources
- John M. Aiken, Shih-Yin Lin, Scott S. Douglas, Edwin F. Greco, Brian D. Thoms, Michael F. Schatz and Marcos D. Caballero. (2013). The Initial State of Students Taking an Introductory Physics MOOC. https://arxiv.org/abs/1307.2533
