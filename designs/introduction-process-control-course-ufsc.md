---
type: design
id: introduction-process-control-course-ufsc
title: "Introduction to process control course (third-semester course at UFSC's CAE program)"
description: The course sequences conceptual process notions (process, actuators and sensors, manipulated and controlled variables, disturbances, open- and closed-loop operation, operating ranges), first-order modelling and system...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: julio-elias-normey-rico-and-marcelo-menezes-morato-2023
    resource: "https://arxiv.org/abs/2310.06001v1"
    title: "Julio Elias Normey-Rico and Marcelo Menezes Morato. (2023). Teaching control with Basic Maths: Introduction to Process Control course as a novel educational approach for undergraduate engineering programs. https://arxiv.org/abs/2310.06001v1"
    author: Julio Elias Normey-Rico and Marcelo Menezes Morato
---

# Introduction to process control course (third-semester course at UFSC's CAE program)

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The course sequences conceptual process notions (process, actuators and sensors, manipulated and controlled variables, disturbances, open- and closed-loop operation, operating ranges), first-order modelling and system characteristics, then the industrial control techniques: "on-off control, proportional control, proportional-integral (PI) control and proportional-integral-derivative (PID) control". The syllabus is "integrally centered in time-domain analyses, considering simple first-order models", with practical topics such as set-point weighting, anti-windup and noise filtering.

## Design Implications

### Context
#### Requirements
- Placed in the third semester, just after basic calculus (limits, derivatives and integrals) and physics (dynamic equations and laws of motions).
#### Constraints
- Demonstrations and assessments such as closed-loop settling time and steady-state error computations are only valid for first-order models.

### Target Learners
- undergraduate Control and Automation Engineering students in their early semesters

### Learning Goals
- analysis and design of simple control systems
- connecting basic mathematics to realistic process control problems

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Process notions** (establish foundations): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Starts the sequence with the basic conceptual notions of processes, variables, disturbances and open- and closed-loop operation before any modelling.
2. **First-order modelling** (build models): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Moves from the basic notions to first-order modelling and system characteristics once foundational concepts are in place.
3. **Control techniques** (introduce techniques): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Then takes up the industrial control techniques in rising sophistication, from on-off through proportional and PI to PID.
4. **Practical topics** (add refinements): no wiki element named. Extends the control techniques with practical topics such as set-point weighting, anti-windup and noise filtering.

## Related Designs
- 

## Examples
-

## Key Sources
- Julio Elias Normey-Rico and Marcelo Menezes Morato. (2023). Teaching control with Basic Maths: Introduction to Process Control course as a novel educational approach for undergraduate engineering programs. https://arxiv.org/abs/2310.06001v1
