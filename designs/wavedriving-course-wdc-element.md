---
type: design
id: wavedriving-course-wdc-element
title: "WaveDriving Course (WDC): a six-module simulator-based DI course with video tutorials, practice, and Electro-Car-Diagram feedback"
description: The WDC is a 50–60 minute instructional course teaching the Driving to Keep Inertia strategy through a cloud-based driving simulator.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: kostantinos-mattas-2025
    resource: "https://www.jrc.ec.europa.eu/"
    title: "Kostantinos Mattas, Antonio Lucas-Alba, Tomer Toledo, Óscar M. Melchor, Shlomo Bekhor, Biagio Ciuffo. (2025). Learning to Car-Follow Using an Inertia-Oriented Driving Technique: A Before-and-After Study on a Closed Circuit. https://www.jrc.ec.europa.eu/"
    author: Kostantinos Mattas, Antonio Lucas-Alba, Tomer Toledo, Óscar M. Melchor, Shlomo Bekhor, Biagio Ciuffo
---

# WaveDriving Course (WDC): a six-module simulator-based DI course with video tutorials, practice, and Electro-Car-Diagram feedback

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The WDC is a 50–60 minute instructional course teaching the Driving to Keep Inertia strategy through a cloud-based driving simulator. As the article states, "The WDC consists of 6 modules, each of which begins with a video tutorial (explaining the specific objectives of the module) followed by a practice period in the simulator." Modules cover controls, speed variations, traffic lights, and springs, with pre/post evaluations; Teaching DI modules introduce an anti-jam distance concept. Participants also receive personalized Electro-Car-Diagrams (ECDs) summarizing speed, fuel, distance, and safety performance across six graphs.

## Design Implications

### Context
#### Requirements
- A laptop or tablet/smartphone with access to the WDC cloud software and simulator
- A session facilitator delivering video tutorials, as in the classroom administration described
#### Constraints
- Sessions in the course are time-limited (between 2.5 and 5 min)
- The current version uses mouse-position-based pedal handling, which the authors link to unexpected simulator distance results

### Target Learners
- Licensed adult drivers without prior knowledge of the DI strategy

### Learning Goals
- Adopt an inertia-oriented car-following strategy
- Understand the connection between following strategy and congestion formation
- Drive more smoothly and with lower fuel consumption

### Claims
- [Wdc Simulator Posttest Lower Speed Variability Fuel](../claims/wdc-simulator-posttest-lower-speed-variability-fuel.md) [+M]
- [Closed Circuit Lmm Fuel Speed Dispersion Distance](../claims/closed-circuit-lmm-fuel-speed-dispersion-distance.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Video tutorial** (instruct): [Direct instruction](../elements/direct-instruction.md). A facilitated video tutorial explains the specific objectives of each module.
2. **Simulator practice** (practice): [Simulation](../elements/simulation.md). Learners practice the Driving to Keep Inertia strategy in the cloud-based driving simulator.
3. **Pre/post evaluation** (assess): [Assess performance](../elements/assess-performance.md). Evaluations around the modules measure driving performance before and after.
4. **ECD feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Each participant receives personalized Electro-Car-Diagrams summarizing their performance.

## Related Designs
- 

## Examples
-

## Key Sources
- Kostantinos Mattas, Antonio Lucas-Alba, Tomer Toledo, Óscar M. Melchor, Shlomo Bekhor, Biagio Ciuffo. (2025). Learning to Car-Follow Using an Inertia-Oriented Driving Technique: A Before-and-After Study on a Closed Circuit. https://www.jrc.ec.europa.eu/
