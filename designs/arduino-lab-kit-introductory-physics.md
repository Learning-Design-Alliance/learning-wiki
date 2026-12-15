---
type: design
id: arduino-lab-kit-introductory-physics
title: Arduino microcontroller lab kit with sensors as a personal student-owned data-acquisition platform
description: The element is a roughly $60 student-purchased lab kit consisting of an Arduino microcontroller and a set of sensors, used across the semester to build microcontroller-driven measurement systems.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: andrew-j-haugen-and-nathan-t-moore-2014
    resource: "https://arxiv.org/abs/1407.7613"
    title: "Andrew J. Haugen and Nathan T. Moore. (2014). A model for including Arduino microcontroller programming in the introductory physics lab. arXiv preprint. https://arxiv.org/abs/1407.7613"
    author: Andrew J. Haugen and Nathan T. Moore
---

# Arduino microcontroller lab kit with sensors as a personal student-owned data-acquisition platform

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The element is a roughly $60 student-purchased lab kit consisting of an Arduino microcontroller and a set of sensors, used across the semester to build microcontroller-driven measurement systems. The Arduino UNO is described as "an 8-bit, 16MHz CPU with 2KB ram for program execution, and 32KB flash ram for program storage" with 20 pins of digital IO, some usable as analog inputs for temperature, humidity, pressure, and distance sensors. Students program it via C++ in the Arduino IDE or control it as a Labview 'slave' data acquisition device.

## Design Implications

### Context
#### Requirements
- All students buy the kit at the beginning of the semester
- The curriculum must begin with a simple discussion of electronics since most sensors interface via voltage
#### Constraints
- Units cost about $30 per board from a variety of vendors online

### Target Learners
- University Physics students, most of whom arrive with no programming background

### Learning Goals
- Programming and sensor development
- Interfacing sensors to microcontrollers
- Data collection and calibration

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Get the kit** (provision): no wiki element named. Each student buys the Arduino-and-sensors kit to own as a personal data-acquisition platform for the semester.
2. **Electronics grounding** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). The curriculum opens with a simple discussion of electronics because most sensors interface via voltage.
3. **Program the board** (practice): no wiki element named. Students program the microcontroller in C++ in the Arduino IDE or drive it as a Labview slave acquisition device.
4. **Interface sensors** (build): no wiki element named. Learners wire temperature, humidity, pressure, and distance sensors to the board's analog inputs.
5. **Collect and calibrate** (apply): no wiki element named. Across the semester students use the kit to build measurement systems, working toward data collection and calibration.

## Related Designs

- [Low-budget Arduino-based sensor kit with datasheet calibration for CanSat atmospheric measurement](cansat-arduino-low-budget-sensor-kit.md)

## Examples
-

## Key Sources
- Andrew J. Haugen and Nathan T. Moore. (2014). A model for including Arduino microcontroller programming in the introductory physics lab. arXiv preprint. https://arxiv.org/abs/1407.7613
