---
type: design
id: sl-osce-station-design-pattern
title: "OSCE-style virtual station design: a distributor serving seven radiology stations, each with an access door, a clinical-situation panel, image monitors, and contextual radiology equipment"
description: This pattern reproduces the standardized OSCE station format inside a 3D virtual world.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: pérez-baena-av-2025
    resource: "https://doi.org/10.2196/68518"
    title: "Pérez-Baena AV, Rudolphi-Solero T, Lorenzo-Álvarez R, Ruiz-Gómez MJ, Sendra-Portero F. (2025). Gamified Learning in a Virtual World for Undergraduate Emergency Radiology Education: Quasi-Experimental Study. JMIR Medical Education. https://doi.org/10.2196/68518"
    author: Pérez-Baena AV, Rudolphi-Solero T, Lorenzo-Álvarez R, Ruiz-Gómez MJ, Sendra-Portero F
---

# OSCE-style virtual station design: a distributor serving seven radiology stations, each with an access door, a clinical-situation panel, image monitors, and contextual radiology equipment

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
This pattern reproduces the standardized OSCE station format inside a 3D virtual world. Each station had "(1) an access door; (2) a panel on the wall describing the clinical situation and the questions to be answered; (3) a table with one or 2 monitors, showing the images of the case; and (4) x-ray or CT equipment to contextualize the place as a radiology room". Sixteen emergency radiology cases were rotated across the seven stations for the seven consecutive student groups, imitating a real OSCE accessed from a single distributor in the virtual world.

## Design Implications

### Context
#### Requirements
- A virtual world space with a distributor giving access to stations, wall panels carrying the clinical vignette and tasks, monitors displaying the images, and radiology equipment to contextualize each room
#### Constraints
- Students reported problems using the camera (avatar vision) and seeing the images properly

### Target Learners
- final-year undergraduate medical students working remotely in teams

### Learning Goals
- interpreting emergency imaging findings
- describing imaging techniques and pathological findings
- establishing differential diagnoses and clinical approaches

### Claims
- Virtual Case Difficulty Variation [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the station** (access): no wiki element named. Enters a radiology station through its access door from the single distributor in the virtual world.
2. **Read the clinical situation** (orient): [Problem Scenario](../elements/problem-scenario.md). Reads the wall panel presenting the clinical vignette and the questions to be answered.
3. **View the case images** (examine): no wiki element named. Inspects the images of the case on the station's monitors.
4. **Interpret and answer** (diagnose): no wiki element named. Works the emergency radiology case by interpreting findings and establishing differential diagnoses and clinical approaches.
5. **Rotate on** (rotate): no wiki element named. Moves through the seven stations as sixteen emergency radiology cases cycle across the consecutive student groups.

## Related Designs
- 

## Examples
-

## Key Sources
- Pérez-Baena AV, Rudolphi-Solero T, Lorenzo-Álvarez R, Ruiz-Gómez MJ, Sendra-Portero F. (2025). Gamified Learning in a Virtual World for Undergraduate Emergency Radiology Education: Quasi-Experimental Study. JMIR Medical Education. https://doi.org/10.2196/68518
