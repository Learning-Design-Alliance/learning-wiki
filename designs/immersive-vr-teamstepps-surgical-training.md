---
type: design
id: immersive-vr-teamstepps-surgical-training
title: 45-minute immersive VR training based on TeamSTEPPS principles with pre- and postdebriefing
description: The intervention is a 45-minute immersive VR-based training delivered via a head-mounted display (Pico Neo 3 Pro Eye with 6DoF), built from 360° filmed scenes of a surgical error whose contributing factors are explain...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: mazur-l-2025
    resource: "https://doi.org/10.2196/66186"
    title: "Mazur L, Butler L, Mitchell C, Lashani S, Buchanan S, Fenison C, Adapa K, Tan X, An S, Ra J. (2025). Effect of Immersive Virtual Reality Teamwork Training on Safety Behaviors During Surgical Cases: Nonrandomized Intervention Versus Controlled Pilot Study. JMIR Medical Education. https://doi.org/10.2196/66186"
    author: Mazur L, Butler L, Mitchell C, Lashani S, Buchanan S, Fenison C, Adapa K, Tan X, An S, Ra J
---

# 45-minute immersive VR training based on TeamSTEPPS principles with pre- and postdebriefing

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 3 studies (1 causal, 1 quant-synthesis, 1 review), `q2`–`q3` · 1 of 3 report an effect size · 3 claims rest on one study

## Description
The intervention is a 45-minute immersive VR-based training delivered via a head-mounted display (Pico Neo 3 Pro Eye with 6DoF), built from 360° filmed scenes of a surgical error whose contributing factors are explained by the Swiss Cheese Model and HFACS. As the article states, "Participants were exposed to a 45-minute immersive VR-based training based on TeamSTEPPS principles to improve safety behaviors." Training included a standardized pre- and postbriefing grounded in TeamSTEPPS principles, in which participants interpreted the TENTS- and HFACS-related factors behind the depicted patient safety incident.

## Design Implications

### Context
#### Requirements
- A VR head-mounted display and 360° filmed scenarios of a realistic surgical error with actors who have lived health care experience
#### Constraints
- Evaluated only as a pilot in a single academic medical center with 10 intervention surgeons

### Target Learners
- surgeons (attendings and residents) in operating room settings

### Learning Goals
- TeamSTEPPS-related safety behaviors including communication, leadership, situation monitoring, and mutual support

### Claims

- [Vr Teamstepps Training Improves Tents Safety Behaviors](../claims/vr-teamstepps-training-improves-tents-safety-behaviors.md) [+M]
- [Virtual patient simulations were delivered via immersive systems (nine studies) or desktop-based platforms (ten studies), all as single-session interventions](../claims/vp-technology-modalities-single-session.md) [~W]
- [In one meta-analysis, modality-effect studies using virtual reality head-mounted displays show larger effects than studies using computer screens or audio-tapes](../claims/modality-effect-stronger-in-virtual-reality.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring the 45-minute immersive VR session as a standardized TeamSTEPPS prebriefing, immersion in the 360° filmed surgical-error scenario, and a postbriefing debrief in which participants interpret the HFACS/TENTS-related factors behind the depicted incident

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **TeamSTEPPS prebriefing** (prepare): no wiki element named. Runs a standardized prebriefing grounded in TeamSTEPPS principles before the VR scenario.
2. **Immersive VR scenario** (immerse): [Simulation](../elements/simulation.md). Immerses surgeons in 360° filmed scenes of a surgical error via a head-mounted display.
3. **Postbriefing debrief** (debrief): [Debrief](../elements/debrief.md). Holds a postbriefing debrief in which participants interpret the factors behind the depicted incident.

## Related Designs

- [VIVEPAPER chemotherapy spill-management VR module](vivepaper-chemotherapy-spill-vr-module.md)
- [Goggleminds VR sepsis simulation delivered on Meta Quest 2 head-mounted displays](goggleminds-vr-sepsis-simulation.md)
- [SVVR delirium care training program: four interactive 360° modules grounded in Bandura's self-efficacy theory](svvr-delirium-care-training-program.md)

## Examples
-

## Key Sources
- Mazur L, Butler L, Mitchell C, Lashani S, Buchanan S, Fenison C, Adapa K, Tan X, An S, Ra J. (2025). Effect of Immersive Virtual Reality Teamwork Training on Safety Behaviors During Surgical Cases: Nonrandomized Intervention Versus Controlled Pilot Study. JMIR Medical Education. https://doi.org/10.2196/66186
