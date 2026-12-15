---
type: design
id: quantum-communications-lab-infieri-workshop
title: Quantum Communications Lab — a 3-hours hands-on workshop at the 6th INFIERI Summer School
description: "A hands-on workshop delivered at the 6th INFIERI Summer School in 2021, where \"Three types of teaching material were prepared for the workshop, whose purpose was mainly to provide the attendees with the necessary skil..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: alberto-sebastián-lombraña-2023
    resource: "https://arxiv.org/abs/2303.01251"
    title: "Alberto Sebastián-Lombraña, Laura Ortiz, Juan P. Brito, Jaime Sáez de Buruaga, Rafael J. Vicente, Ruben B. Mendez, Rafael Artiñano, Vicente Martín. (2023). Teaching quantum communications through a hands-on laboratory. https://arxiv.org/abs/2303.01251"
    author: Alberto Sebastián-Lombraña, Laura Ortiz, Juan P. Brito, Jaime Sáez de Buruaga, Rafael J. Vicente, Ruben B. Mendez, Rafael Artiñano, Vicente Martín
---

# Quantum Communications Lab — a 3-hours hands-on workshop at the 6th INFIERI Summer School

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A hands-on workshop delivered at the 6th INFIERI Summer School in 2021, where "Three types of teaching material were prepared for the workshop, whose purpose was mainly to provide the attendees with the necessary skills to continue their learning autonomously." It combined a short theoretical introduction, assisted setup of a Python environment with Qiskit and Netsquid, and six exercises for fixing contents and self-evaluation, including an exercise using the MadQCI network interface.

## Design Implications

### Context
#### Requirements
- Participants' own computers for setting up the working environment
- Access to the MadQCI network for the real quantum distributed key exercise
#### Constraints
- The workshop time was limited, so exercises were delivered in a single script so each attendee could start working when ready

### Target Learners
- young engineers and physicists who worked using sophisticated instrumentation daily
- PhD students

### Learning Goals
- simulating a whole QKD quantum system
- using a real quantum system
- continuing learning about quantum communications autonomously

### Claims
- [Quantum Comm Lab Positive Student Feedback](../claims/quantum-comm-lab-positive-student-feedback.md) [+W]

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): sequencing the 3-hour workshop from a short theoretical introduction, through simulation exercises building a whole QKD system in Qiskit/Netsquid, to running the real quantum key-distribution exercise via remote access to the MadQCI network

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Theoretical introduction** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). Opens the workshop with a short theoretical introduction to quantum communications.
2. **Environment setup** (prepare): [Guided Practice](../elements/guided-practice.md). Attendees set up a Python environment with Qiskit and Netsquid with assistance.
3. **Exercises** (practice): [Practice](../elements/practice.md). Attendees work through six exercises to fix contents and self-evaluate.
4. **Real-network exercise** (apply): [Application](../elements/application.md). Attendees use the MadQCI network interface for the real quantum distributed key exercise.

## Related Designs
- 

## Examples
-

## Key Sources
- Alberto Sebastián-Lombraña, Laura Ortiz, Juan P. Brito, Jaime Sáez de Buruaga, Rafael J. Vicente, Ruben B. Mendez, Rafael Artiñano, Vicente Martín. (2023). Teaching quantum communications through a hands-on laboratory. https://arxiv.org/abs/2303.01251
