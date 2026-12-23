---
type: design
id: dual-persona-learning-by-teaching-cbt-framework
title: Dual-persona learning by teaching framework for CBT skill practice
description: "The article grounds its system in two educational-psychology theories, stating the design \"is grounded in two established theories from educational psychology: learning by teaching and the zone of proximal development..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: notsu-h-2026
    resource: "https://doi.org/10.2196/94750"
    title: "Notsu H, Flathers M, Herpertz J, Neumann A, Ospina-Pinillos L, Torous J. (2026). Development of a Learning by Teaching Framework for Cognitive Behavioral Therapy Skill Building Using Commonly Accessible AI: Design and Feasibility Study. JMIR Formative Research. https://doi.org/10.2196/94750"
    author: Notsu H, Flathers M, Herpertz J, Neumann A, Ospina-Pinillos L, Torous J
---

# Dual-persona learning by teaching framework for CBT skill practice

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article grounds its system in two educational-psychology theories, stating the design "is grounded in two established theories from educational psychology: learning by teaching and the zone of proximal development." A single LLM alternates between Ann, an AI student fixated on a cognitive distortion who "resists emotional support and problem-solving and responds only to cognitive restructuring," and Alex, a facilitator offering scaffolding from conceptual hints to explicit scripts. The user acts as a mentor who identifies and restructures the student's distortion, shifting them from recipient of simulated empathy to active agent teaching the skill.

## Design Implications

### Context
#### Requirements
- The system is predicated on the user having already received a formal introduction to the skill from a clinician; it does not provide initial teaching of cognitive restructuring.
#### Constraints
- The article states educational and clinical value remains untested and the evaluation used simulated transcripts rather than actual use by patients or therapists.

### Target Learners
- Patients who have learned cognitive restructuring from their human therapist and need practice exercises

### Learning Goals
- Cognitive restructuring skill practice toward becoming their own therapist

### Claims
- Icc 083 Across 18 Cbt Chatbot Transcripts [+M]
- [Clarity And Support Gains Version 3](../claims/clarity-and-support-gains-version-3.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Arrive pre-taught** (prerequisite): no wiki element named. Enters having already learned cognitive restructuring from a clinician, since the system provides no initial teaching.
2. **Meet the student** (scenario): [Problem Scenario](../elements/problem-scenario.md). Engages Ann, an AI student fixated on a cognitive distortion who resists anything but cognitive restructuring.
3. **Mentor the student** (teaching): [Peer Teaching](../elements/peer-teaching.md). Teaches the skill by identifying and restructuring the student's distortion.
4. **Take facilitation** (support): [Provide guidance](../elements/provide-guidance.md). Receives scaffolding from Alex when needed, ranging from conceptual hints to explicit scripts.
5. **Become own therapist** (transfer): no wiki element named. Shifts from recipient of simulated empathy to active agent practicing the skill toward self-therapy.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Notsu H, Flathers M, Herpertz J, Neumann A, Ospina-Pinillos L, Torous J. (2026). Development of a Learning by Teaching Framework for Cognitive Behavioral Therapy Skill Building Using Commonly Accessible AI: Design and Feasibility Study. JMIR Formative Research. https://doi.org/10.2196/94750
