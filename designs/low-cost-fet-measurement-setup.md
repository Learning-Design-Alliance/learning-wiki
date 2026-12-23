---
type: design
id: low-cost-fet-measurement-setup
title: "Low-cost measurement setup: pre-patterned IDE substrates below 10 € per device, standard alligator-clip connections, and microampere-level currents compatible with low-cost SMUs"
description: The platform is designed around inexpensive, widely available hardware.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: yigit-sozen-2026
    resource: "https://doi.org/10.1088/1361-6404/aeb51a"
    title: "Yigit Sozen, Tayfun Kutlu, Juan J. Riquelme, Andres Castellanos-Gomez. (2026). Hands-on fabrication of 2D material field-effect transistors for the classroom using off-the-shelf ionic gel. Eur. J. Phys. 47 065501. https://doi.org/10.1088/1361-6404/aeb51a"
    author: Yigit Sozen, Tayfun Kutlu, Juan J. Riquelme, Andres Castellanos-Gomez
---

# Low-cost measurement setup: pre-patterned IDE substrates below 10 € per device, standard alligator-clip connections, and microampere-level currents compatible with low-cost SMUs

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The platform is designed around inexpensive, widely available hardware. Interdigitated electrode substrates are "relatively inexpensive (typically below 10 € per device)" due to their use in electrochemistry and biosensing; their millimeter-scale contact pads allow connections with standard alligator clips, and the measured currents (microampere range) mean "a lower-cost SMU instrument would be fully adequate for device characterization."

## Design Implications

### Context
#### Requirements
- A source-measure unit capable of microampere-level current measurement
- Programmable power supplies connected back-to-back for bipolar gate-voltage sweeps
#### Constraints
- Devices were characterized with a homebuilt probe station; the article notes micromanipulated probe needles can be avoided but does not state they cannot be used

### Target Learners
- undergraduate students
- instructors in resource-limited teaching laboratories

### Learning Goals
- electrical characterization of transistor devices with minimal infrastructure

### Claims
- [Ionic Gel Fet Fabrication Workflow](ionic-gel-fet-fabrication-workflow.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Yigit Sozen, Tayfun Kutlu, Juan J. Riquelme, Andres Castellanos-Gomez. (2026). Hands-on fabrication of 2D material field-effect transistors for the classroom using off-the-shelf ionic gel. Eur. J. Phys. 47 065501. https://doi.org/10.1088/1361-6404/aeb51a
