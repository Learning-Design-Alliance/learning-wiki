---
type: design
id: vrpst-virtual-audience-setup
title: "VRPST training setup: virtual audience with PowerPoint slides in a room modeled on the real presentation room"
description: The VRPST application let participants rehearse explaining a card game in front of four virtual avatars using five fixed PowerPoint slides.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: bachmann-m-2023
    resource: "https://doi.org/10.3389/frvir.2023.1242544"
    title: "Bachmann M, Subramaniam A, Born J and Weibel D (2023). Virtual reality public speaking training: effectiveness and user technology acceptance. Front. Virtual Real. 4:1242544. https://doi.org/10.3389/frvir.2023.1242544"
    author: Bachmann M, Subramaniam A, Born J and Weibel D
---

# VRPST training setup: virtual audience with PowerPoint slides in a room modeled on the real presentation room

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The VRPST application let participants rehearse explaining a card game in front of four virtual avatars using five fixed PowerPoint slides. The virtual space "was designed to resemble the room where the subsequent actual presentations took place," with four avatars sitting in an idle position and slide distribution randomized. Participants controlled the slides with a Bluetooth device; the setup used an HTC Vive with a Unity-built scenario and avatars created in Character Creator.

## Design Implications

### Context
#### Requirements
- VR hardware (HTC Vive and a computer with the specified GPU/CPU) and a Unity-built scenario with a virtual audience
#### Constraints
- The training session was done without specific feedback, and the five slides could not be altered by participants

### Target Learners
- students preparing oral presentations

### Learning Goals
- explaining content to an audience and practicing presentation delivery

### Claims
- [Vrpst Better Rules Explanation](../claims/vrpst-better-rules-explanation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **VR rehearsal** (simulate): [Act It Out](../elements/act-it-out.md). Rehearse explaining the card game aloud to four idle virtual avatars.
2. **Slide-run delivery** (deliver): no wiki element named. Advance the five fixed, randomized slides with a Bluetooth clicker while presenting.
3. **Actual presentation** (transfer): no wiki element named. Carry the rehearsed delivery into the real presentation in the room the virtual space was modeled on.

## Related Designs
- 

## Examples
-

## Key Sources
- Bachmann M, Subramaniam A, Born J and Weibel D (2023). Virtual reality public speaking training: effectiveness and user technology acceptance. Front. Virtual Real. 4:1242544. https://doi.org/10.3389/frvir.2023.1242544
