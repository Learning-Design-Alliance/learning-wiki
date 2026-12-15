---
type: design
id: rostrac-three-step-curriculum
title: "RoSTraC: a three-step, proficiency-based surgical residency training curriculum progressing from simulation to laboratory to operating room"
description: "RoSTraC is a structured curriculum for surgical residents combining \"a three-step training curriculum including multimodal learning contents\": theory with VR simulation (step 1, about 3 months), laboratory training on..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: thomaschewski-m-2024
    resource: "https://doi.org/10.1007/s11701-023-01813-6"
    title: "Thomaschewski M, Kist M, Zimmermann M, Benecke C, Kalff JC, Krüger CM, Mann B, Türler A, Keck T, Hummel R. (2024). Conception and prospective multicentric validation of a Robotic Surgery Training Curriculum (RoSTraC) for surgical residents: from simulation via laboratory training to integration into the operation room. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-023-01813-6"
    author: Thomaschewski M, Kist M, Zimmermann M, Benecke C, Kalff JC, Krüger CM, Mann B, Türler A, Keck T, Hummel R
---

# RoSTraC: a three-step, proficiency-based surgical residency training curriculum progressing from simulation to laboratory to operating room

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
RoSTraC is a structured curriculum for surgical residents combining "a three-step training curriculum including multimodal learning contents": theory with VR simulation (step 1, about 3 months), laboratory training on training boxes and synthetic biological organ models (step 2, about 3–6 months), and supervised on-patient operating-room practice (step 3, about 6 months). Exercises carry expert-defined benchmark times, and trainees repeat exercises until objectives are met. The pattern operationalizes progression from simple bimanual tasks to complete robotic procedures with graded complexity.

## Design Implications

### Context
#### Requirements
- Successful completion of VR training is required before step 2; taking over console steps in the operating room should only occur after passing step 2
#### Constraints
- Validated only on DaVinci Xi and Si systems; transferability to other robotic systems "remains unclear and needs to be investigated"

### Target Learners
- surgical residents in visceral and general surgery

### Learning Goals
- robot-assisted surgery basic and complex procedural skills
- safe integration into a robotic surgical team

### Claims
- [Rostrac Step2 Gears Improvement](../claims/rostrac-step2-gears-improvement.md) [+M]
- [Rostrac Step3 Console Procedures](../claims/rostrac-step3-console-procedures.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): sequencing residents' hands-on robotic-surgery training as theory pre-learning, feedback-rich VR and lab practice in a safe setting, proficiency assessment against expert benchmark standards, then supervised real operating-room performance

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Step 1: theory with VR simulation** (build foundations): [Simulation](../elements/simulation.md). Studies theory and trains in VR simulation for about 3 months.
2. **Step 2: laboratory training** (practice skills): [Part-task practice](../elements/part-task-practice.md). After successful completion of VR training, trains on training boxes and synthetic biological organ models, repeating exercises until objectives are met.
3. **Step 3: supervised operating-room practice** (perform): [Whole-task performance](../elements/whole-task-performance.md). Takes over console steps in on-patient operating-room practice only after passing step 2.

## Related Designs
- Mastery Learning

## Examples
-

## Key Sources
- Thomaschewski M, Kist M, Zimmermann M, Benecke C, Kalff JC, Krüger CM, Mann B, Türler A, Keck T, Hummel R. (2024). Conception and prospective multicentric validation of a Robotic Surgery Training Curriculum (RoSTraC) for surgical residents: from simulation via laboratory training to integration into the operation room. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-023-01813-6
