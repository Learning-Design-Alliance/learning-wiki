---
type: design
id: endoscope-simulator-recording-system-in-plane
title: Endoscope-equipped simulator with simultaneous endoscopic and ultrasound recording
description: The teaching system is a simulator device consisting of an ultrasound probe, a simulated vessel, a needle, and an endoscope connected to a computer to visualize the image inside the simulated vessel.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: kikuchi-m-2021
    resource: "https://doi.org/10.1097/MD.0000000000027201"
    title: "Kikuchi M, Asao T, Tokumine J, Lefor AK, Matsushima H, Andoh H, Tanaka K, Kanamoto M, Ideno Y. (2021). A novel system for teaching the in-plane vascular access technique: a simulation study. Medicine. https://doi.org/10.1097/MD.0000000000027201"
    author: Kikuchi M, Asao T, Tokumine J, Lefor AK, Matsushima H, Andoh H, Tanaka K, Kanamoto M, Ideno Y
---

# Endoscope-equipped simulator with simultaneous endoscopic and ultrasound recording

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The teaching system is a simulator device consisting of an ultrasound probe, a simulated vessel, a needle, and an endoscope connected to a computer to visualize the image inside the simulated vessel. An endoscope is inserted into the simulated vessel, and "Endoscopic and ultrasound views are recorded and saved in the computer simultaneously", enabling blinded expert evaluation of success, puncture accuracy, and needle tip visualization. Recordings were numbered and randomized by computer to conceal participant identity.

## Design Implications

### Context
#### Requirements
- Recorded images must be measurable at different magnifications, with actual distances calculated using a magnification ratio derived from measured versus actual needle diameter
#### Constraints
- Images from 5 of 47 participants could not be used for accuracy evaluation (1 unclear, 4 computer error)

### Target Learners
- health care providers learning ultrasound-guided vascular access

### Learning Goals
- visualizing and evaluating needle position inside the vessel during in-plane puncture

### Claims

- [Puncture accuracy improved for needle tip distance but not for needle shaft distance after training with the modular system](../claims/needle-tip-accuracy-improved-shaft-not.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Simulator puncture practice** (practice): [Simulation](../elements/simulation.md). Perform in-plane puncture on a simulated vessel using the ultrasound probe, needle, and endoscope.
2. **Simultaneous recording** (capture): no wiki element named. Have endoscopic and ultrasound views of the puncture recorded and saved on the computer.
3. **Blinded expert evaluation** (assess): [Assess performance](../elements/assess-performance.md). Have success, puncture accuracy, and needle tip visualization judged by blinded experts.

## Related Designs

- [Competency-based modular teaching system for the long-axis in-plane technique](competency-based-modular-in-plane-teaching-system.md)
- [Self-contained asynchronous ultrasound-guided PIV training cart](us-piv-asynchronous-training-cart.md)

## Examples
-

## Key Sources
- Kikuchi M, Asao T, Tokumine J, Lefor AK, Matsushima H, Andoh H, Tanaka K, Kanamoto M, Ideno Y. (2021). A novel system for teaching the in-plane vascular access technique: a simulation study. Medicine. https://doi.org/10.1097/MD.0000000000027201
