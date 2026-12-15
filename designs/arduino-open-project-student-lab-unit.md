---
type: design
id: arduino-open-project-student-lab-unit
title: Arduino open-project student-lab teaching unit
description: A project-based lab for third-year fundamental physics students at Paris-Sud, organized as a two-day training period on Arduino boards and sensors followed by a five-day project period in which pairs conceive, build,...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: f-bouquet-2015
    resource: "http://www.PhysicsReImagined.com"
    title: "F. Bouquet, J. Bobroff, M. Fuchs-Gallezot, and L. Maurines. (2015). Project-based physics labs using low-cost open-source hardware. http://www.PhysicsReImagined.com"
    author: F. Bouquet, J. Bobroff, M. Fuchs-Gallezot, and L. Maurines
---

# Arduino open-project student-lab teaching unit

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A project-based lab for third-year fundamental physics students at Paris-Sud, organized as a two-day training period on Arduino boards and sensors followed by a five-day project period in which pairs conceive, build, test, and measure a phenomenon of their own choosing. The main pedagogical objective is "a realistic introduction to experimental physics", focusing on how to perform a scientific study. Students brainstorm topics collectively with no pre-made topic list, teachers validate feasibility and mentor, and assessment is a 15-minute oral exam and a written report.

## Design Implications

### Context
#### Requirements
- A large set of diverse low-cost materials and sensors must be available so students can choose their own topics
- Teachers validate project feasibility and check for special needs
- Students must produce measurements, explain what they did and why, and discuss the physics
#### Constraints
- The Arduino boards' specifications present strong limitations compared to specialized data acquisition cards in terms of digitalization and sampling rate
- Students are told to expect delays or changes to their original project

### Target Learners
- third-year university fundamental physics students

### Learning Goals
- experimental physics skills from experiment conception to data analysis and interpretation
- autonomy in leading a research project
- team work

### Claims
- [Arduino Open Projects All Pairs Produced Working Setups](../claims/arduino-open-projects-all-pairs-produced-working-setups.md) [+M]
- [Open Project Students Emphasize Experimental Process](../claims/open-project-students-emphasize-experimental-process.md) [+M]

## Patterns Used
- [Student-Owned Open-Ended Projects](../patterns/student-owned-open-ended-projects.md): Running the five-day project period as student-defined open-ended projects—pairs choose their own phenomenon to study (no pre-made topic list), with teachers validating feasibility and mentoring, culminating in an oral defense and written report

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Arduino training** (builds tool skills): [Guided Practice](../elements/guided-practice.md). Spend a two-day training period learning to work with Arduino boards and sensors with support before the open project.
2. **Topic brainstorm** (generates questions): no wiki element named. Brainstorm collectively what phenomenon to study, with no pre-made topic list.
3. **Feasibility check** (validates and mentors): [Provide guidance](../elements/provide-guidance.md). Have teachers validate the pair's project feasibility and mentor them, checking for special needs.
4. **Open project** (drives inquiry): [Experimentation](../elements/experimentation.md). Over five days, pairs conceive, build, test, and measure a phenomenon of their own choosing.
5. **Oral defense and report** (assesses performance): [Performance-Based Assessment](../elements/performance-based-assessment.md). Defend the project in a 15-minute oral exam and explain what was done and why in a written report.

## Related Designs

- [Low-budget Arduino-based sensor kit with datasheet calibration for CanSat atmospheric measurement](cansat-arduino-low-budget-sensor-kit.md)

## Examples
-

## Key Sources
- F. Bouquet, J. Bobroff, M. Fuchs-Gallezot, and L. Maurines. (2015). Project-based physics labs using low-cost open-source hardware. http://www.PhysicsReImagined.com
