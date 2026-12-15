---
type: design
id: robot-alien-creature-inquiry-exercise-structure
title: "Robot-as-alien-creature inquiry exercise structure: demonstration, model-and-experiment assignment, group hands-on testing, closure"
description: "A lesson-level pattern that emulates an ethological research situation: the teacher presents a robot whose controller is unknown, demonstrates its light-following behavior, then asks students to 'develop a model of th..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-16
sources:
  - id: juan-pablo-carbajal-2011
    resource: "https://arxiv.org/abs/1108.4440v1"
    title: "Juan Pablo Carbajal, Dorit Assaf, Emanuel Benker. (2011). Promoting scientific thinking with robots. https://arxiv.org/abs/1108.4440v1"
    author: Juan Pablo Carbajal, Dorit Assaf, Emanuel Benker
---

# Robot-as-alien-creature inquiry exercise structure: demonstration, model-and-experiment assignment, group hands-on testing, closure

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A lesson-level pattern that emulates an ethological research situation: the teacher presents a robot whose controller is unknown, demonstrates its light-following behavior, then asks students to 'develop a model of the internal works of the robot and to produce a hypothesis veriﬁable through experimentation'. Students work in small groups of 3-4 that they form themselves, run their proposed experiments on the robots, and the activity closes with either teacher explanation or student reports. The authors 'did not correct the models', only suggested simplifications to ease verification.

## Design Implications

### Context
#### Requirements
- Enough robots available so students can perform their experiments, or a teacher-selected subset of experiments tried on one robot
- Teacher visits groups to discuss whether experiments can decide whether a model should be discarded
- If demonstration of light tracking is desired, calibration prior to demonstration
#### Constraints
- The closure is left to the teacher's criteria; in the reported run time constraints led to teacher explanation of the controller rather than student reports

### Target Learners
- 3rd year bachelor mechatronics students
- students in courses from general introduction to science to hardware oriented lectures

### Learning Goals
- scientific thinking and reasoning
- hypothesis formation
- experimental verification of models

### Claims
- Model Test Rework Cycle Emerged Naturally [+M]
- [Robot Exercise Hypothesis Goal Met No Group Solved](../claims/robot-exercise-hypothesis-goal-met-no-group-solved.md) [+M]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): students construct a model of the robot's unknown controller, derive testable hypotheses from it, run group experiments that put predictions at risk, and iterate by discussing whether the model should be discarded or reworked

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Demonstration** (demonstrates): [Demonstration](../elements/demonstration.md). Teacher presents the robot with an unknown controller and demonstrates its light-following behavior.
2. **Group hands-on testing** (experimenting): [Experimentation](../elements/experimentation.md). Self-formed small groups run their proposed experiments on the robots.
3. **Model test/rework discussion** (evaluating): [Model Revision](../elements/model-revision.md). Teacher visits groups to discuss whether experiments decide a model should be discarded, without correcting the models.
4. **Closure** (closing): no wiki element named. Activity closes with teacher explanation of the controller or student reports.

## Related Designs

- [Open-inquiry light-decay laboratory pattern: model proposal, measurement with accessible devices, and validity-range discussion](open-inquiry-light-decay-lab-pattern.md)

## Examples
-

## Key Sources
- Juan Pablo Carbajal, Dorit Assaf, Emanuel Benker. (2011). Promoting scientific thinking with robots. https://arxiv.org/abs/1108.4440v1
