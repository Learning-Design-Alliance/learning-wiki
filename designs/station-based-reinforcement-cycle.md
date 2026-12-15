---
type: design
id: station-based-reinforcement-cycle
title: "Station-based reinforcement cycle: lecture, simulation, then physical station application with feedback"
description: A lesson-level design in which each control topic is first explained in the course, then reinforced through simulation in Matlab and Simulink, and finally applied on a physical didactic station, with feedback at the e...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: navarro-durán-d-2023
    resource: "https://doi.org/10.3389/feduc.2022.1022888"
    title: "Navarro-Durán D, Félix-Herrán LC, Membrillo-Hernández J, Craig KC, Ramírez-Cadena MJ and Ramírez-Mendoza RA (2023) Active learning to develop disciplinary competencies related to automatic control in engineering curricula using low cost do-it-yourself didactic stations. Front. Educ. 7:1022888. https://doi.org/10.3389/feduc.2022.1022888"
    author: Navarro-Durán D, Félix-Herrán LC, Membrillo-Hernández J, Craig KC, Ramírez-Cadena MJ and Ramírez-Mendoza RA
---

# Station-based reinforcement cycle: lecture, simulation, then physical station application with feedback

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A lesson-level design in which each control topic is first explained in the course, then reinforced through simulation in Matlab and Simulink, and finally applied on a physical didactic station, with feedback at the end of each topic. Teams of at most three students share a station. The stations implement the course's common concepts: "(1) transient response, (2) open and close loop, (3) system identification, and (4) PID controller design and implementation".

## Design Implications

### Context
#### Requirements
- Teams with "a maximum of three students were assigned to work in each station" so students can collaborate on the hardware.
#### Constraints
- Some topics do not transfer to all stations: "transient response, system identification, and Ziegler–Nichol's method are not appropriate for the ball and beam, propeller and arm, and inverted pendulum".

### Target Learners
- Undergraduate engineering students in Control Engineering and Computerized Control courses

### Learning Goals
- Transient response analysis
- Open and closed loop comparison
- System identification
- PID controller design and implementation

### Claims
- [Didactic Stations Higher Overall Course Average](../claims/didactic-stations-higher-overall-course-average.md) [+M]

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): For each control topic, the design runs the pattern's sequence: lecture grounds students in theory, Matlab/Simulink simulation lets them practice and predict results, and the physical didactic station serves as the real experiment validating those results, with feedback closing each cycle

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lecture** (Grounds theory): no wiki element named. Each control topic is first explained in the course before any hands-on work.
2. **Simulation** (Practice and predict): [Simulation](../elements/simulation.md). Students reinforce the topic by practicing and predicting results in Matlab and Simulink.
3. **Physical station** (Validates results): [Experimentation](../elements/experimentation.md). Teams of at most three students apply the topic on a real didactic station experiment.
4. **Feedback** (Closes the cycle): [Provide Feedback](../elements/provide-feedback.md). Feedback is given at the end of each topic to close the reinforcement cycle.

## Related Designs
- 

## Examples
-

## Key Sources
- Navarro-Durán D, Félix-Herrán LC, Membrillo-Hernández J, Craig KC, Ramírez-Cadena MJ and Ramírez-Mendoza RA (2023) Active learning to develop disciplinary competencies related to automatic control in engineering curricula using low cost do-it-yourself didactic stations. Front. Educ. 7:1022888. https://doi.org/10.3389/feduc.2022.1022888
