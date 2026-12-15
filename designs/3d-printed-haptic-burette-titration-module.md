---
type: design
id: 3d-printed-haptic-burette-titration-module
title: 3D-printed haptic burette tethered to a digitized titration simulation
description: "A cost-effective tangible user interface for chemistry education: \"a 3D-printed tangible that is an accurate facsimile of the sort of expensive glassware that chemists use in real laboratories is tethered to a laptop..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-01
sources:
  - id: johnson-glenberg-mc-2023
    resource: "https://doi.org/10.3389/frvir.2023.1047833"
    title: "Johnson-Glenberg MC, Yu CSP, Liu F, Amador C, Bao Y, Yu S and LiKamWa R (2023), Embodied mixed reality with passive haptics in STEM education: randomized control study with chemistry titration. Front. Virtual Real. 4:1047833. https://doi.org/10.3389/frvir.2023.1047833"
    author: Johnson-Glenberg MC, Yu CSP, Liu F, Amador C, Bao Y, Yu S and LiKamWa R
---

# 3D-printed haptic burette tethered to a digitized titration simulation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A cost-effective tangible user interface for chemistry education: "a 3D-printed tangible that is an accurate facsimile of the sort of expensive glassware that chemists use in real laboratories is tethered to a laptop with a digitized lesson." The burette comprises a cylindrical burette section, stand, base, stopcock lever, breadboard, potentiometer, resistor, wires, an Arduino Uno and a USB cable; turning the stopcock changes potentiometer resistance to control droplet speed on screen. It provides passive haptics — tactile feedback from a solid object mimicking its virtual counterpart without counteracting forces.

## Design Implications

### Context
#### Requirements
- An Arduino-connected potentiometer to transduce stopcock rotation into screen control
- a Unity-based titration simulation module with virtual burette, beaker, meniscus view and data chart
#### Constraints
- The device is passive haptics only — it conveys a constant force or tactile sensation based on geometry and texture, with no active force feedback.

### Target Learners
- college chemistry students
- high school chemistry students in rural and low SES classrooms

### Learning Goals
- titration procedure and computation
- gesturally congruent laboratory skills

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Handle the tangible burette** (Orient): [Concrete Modeling](../elements/concrete-modeling.md). Grasp a physical facsimile of real laboratory glassware tethered to the lesson.
2. **Feel the passive haptics** (Situate): no wiki element named. Experience tactile feedback from the solid object that mimics its virtual counterpart.
3. **Turn the stopcock** (Act): [Simulation](../elements/simulation.md). Rotate the stopcock to control the droplet speed in the on-screen titration.
4. **Read the meniscus and chart** (Interpret): no wiki element named. Monitor the titration through the simulation's meniscus view and data chart.

## Related Designs
- 

## Examples
-

## Key Sources
- Johnson-Glenberg MC, Yu CSP, Liu F, Amador C, Bao Y, Yu S and LiKamWa R (2023), Embodied mixed reality with passive haptics in STEM education: randomized control study with chemistry titration. Front. Virtual Real. 4:1047833. https://doi.org/10.3389/frvir.2023.1047833
