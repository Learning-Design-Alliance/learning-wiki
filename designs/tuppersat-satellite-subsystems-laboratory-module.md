---
type: design
id: tuppersat-satellite-subsystems-laboratory-module
title: TupperSat Satellite Subsystems laboratory module
description: "A 10-credit second-term module in UCD's 12-month MSc in Space Science & Technology in which student teams complete a full satellite development cycle in a 12-week term: they design, build, launch by weather balloon, o..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: david-murphy-2020
    resource: "https://arxiv.org/abs/2010.03332"
    title: "David Murphy, Robert Jeffrey, Deirdre Coffey, Morgan Fraser, Sheila McBreen, Lorraine Hanlon. (2020). TupperSats: Thinking Inside the Box for Space Systems Engineering. https://arxiv.org/abs/2010.03332"
    author: David Murphy, Robert Jeffrey, Deirdre Coffey, Morgan Fraser, Sheila McBreen, Lorraine Hanlon
---

# TupperSat Satellite Subsystems laboratory module

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A 10-credit second-term module in UCD's 12-month MSc in Space Science & Technology in which student teams complete a full satellite development cycle in a 12-week term: they design, build, launch by weather balloon, operate and recover a payload on a standardised platform. Teams receive a starter kit (Raspberry Pi, GPS, sensors, LoRa transceiver, power bank), a EUR 100 budget for additional materials, and must pass Preliminary Design, Flight Readiness and Flight Acceptance Reviews before launch. Instructors act as customer and launch authority, and the module "adopts a tailored version of project phases, from Phase A (Feasibility) to Phase E (Operations)".

## Design Implications

### Context
#### Requirements
- Teams must build within a household plastic storage container enclosure, under 1 kg mass, using the specified balloon attachment
- Teams must telemeter location, altitude, internal and external temperature and air pressure via the instructor-operated ground segment
- Assessment combines group deliverables (25%), an individual final report (15%) and continuous assessment (60%)
#### Constraints
- Requires substantial staffing: two staff spending a combined about 4-6 full days per week on the module
- Annual consumable costs run to EUR 2000-2500, about half spent on the launch campaign

### Target Learners
- postgraduate MSc students from science, engineering or mathematics backgrounds

### Learning Goals
- systems engineering
- project management
- embedded programming in Python
- teamwork and documentation

### Claims
- [Tuppersat Module Six Years 64 Students](../claims/tuppersat-module-six-years-64-students.md) [+M]

## Patterns Used
- [Project-Based Learning](../patterns/project-based-learning.md): teams are launched on an authentic satellite-development problem and carry it through sustained design work and milestone reviews (PDR, FRR, FAR) to a tangible product—a built, flown and recovered payload—evaluated by instructors acting as customer and launch authority

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Mission launch** (frame): no wiki element named. Teams are launched on an authentic satellite-development mission with hard constraints, a starter kit and a small budget.
2. **Design to PDR** (design): no wiki element named. Teams carry out sustained design work on their payload and take it to the Preliminary Design Review.
3. **Build** (construct): [Act](../elements/act.md). Teams produce the payload hardware inside the required enclosure and mass limit.
4. **Flight-readiness reviews** (gate): no wiki element named. Teams submit their system at structured checkpoints and must pass the reviews before they may fly.
5. **Launch and operate** (fly): no wiki element named. Teams fly the payload by weather balloon and telemeter position and sensor data through the ground segment.
6. **Recover** (close the mission): no wiki element named. Teams recover the flown payload, completing the development cycle with a tangible product.
7. **Assessment** (evaluate): [Assess performance](../elements/assess-performance.md). Instructors acting as customer and launch authority judge deliverables, continuous assessment and the individual final report.

## Related Designs
- 

## Examples
-

## Key Sources
- David Murphy, Robert Jeffrey, Deirdre Coffey, Morgan Fraser, Sheila McBreen, Lorraine Hanlon. (2020). TupperSats: Thinking Inside the Box for Space Systems Engineering. https://arxiv.org/abs/2010.03332
