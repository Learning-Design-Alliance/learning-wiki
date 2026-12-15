---
type: design
id: acadicus-vr-neonatal-resuscitation-platform
title: Acadicus-based VR neonatal resuscitation training platform simulating a 30-week neonate aligned to NRP 8th edition guidelines
description: "The article describes a VR training platform built in Acadicus (Arch Virtual) with a multidisciplinary team, simulating \"a 30-week neonate experiencing respiratory distress, with scenarios aligned to the Neonatal Resu..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: trinh-giakhanh-2025
    resource: "https://doi.org/10.1038/s41372-025-02382-2"
    title: "Trinh GiaKhanh, Ho T. T Binh, Eickhoff Jens C., McAdams Ryan M. (2025). Feasibility of virtual reality-based simulation for neonatal resuscitation training: a pilot study at an international site. Journal of Perinatology. https://doi.org/10.1038/s41372-025-02382-2"
    author: Trinh GiaKhanh, Ho T. T Binh, Eickhoff Jens C., McAdams Ryan M
---

# Acadicus-based VR neonatal resuscitation training platform simulating a 30-week neonate aligned to NRP 8th edition guidelines

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article describes a VR training platform built in Acadicus (Arch Virtual) with a multidisciplinary team, simulating "a 30-week neonate experiencing respiratory distress, with scenarios aligned to the Neonatal Resuscitation Program® (NRP) 8th edition guidelines". The virtual neonate exhibits chest rise, retractions, and vital-sign changes providing real-time dynamic feedback, and participants use Meta Quest 2 headsets to practice mask ventilation, MR. SOPA corrective steps, and post-resuscitation care in a fully equipped virtual resuscitation room.

## Design Implications

### Context
#### Requirements
- Meta Quest 2 head-mounted displays and handheld controllers; stable internet connectivity for real-time remote instructor participation; pre-recorded English-language instructions with human translation
#### Constraints
- The VR system interface and pre-recorded instructional content were English-only, lacking built-in multilingual capabilities; procedural elements such as endotracheal intubation and chest compressions may lack tactile realism because haptic feedback systems remain in early stages of development

### Target Learners
- healthcare providers involved in neonatal care (neonatologists, pediatric residents, NICU hospitalists, nurses, allied health professionals)

### Learning Goals
- neonatal resuscitation cognitive decision-making, NRP algorithm adherence, and team-based communication skills

### Claims
- [Vr Neonatal Resuscitation Training Feasible Vietnam](../claims/vr-neonatal-resuscitation-training-feasible-vietnam.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-scenario instructions** (guide): [Procedural Information](../elements/procedural-information.md). Orients learners through pre-recorded English-language instructions before the scenario.
2. **Enter VR resuscitation scenario** (immerse): [Problem Scenario](../elements/problem-scenario.md). Places the learner in a fully equipped virtual resuscitation room with a 30-week neonate in respiratory distress.
3. **Practice resuscitation skills** (practice): [Practice](../elements/practice.md). Has learners practice mask ventilation, MR. SOPA corrective steps, and post-resuscitation care.
4. **Read dynamic vital-sign feedback** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Shows chest rise, retractions, and vital-sign changes as real-time dynamic feedback the learner adjusts to.
5. **Remote instructor coaching** (coach): no wiki element named. Supports the learner during the scenario through an instructor participating remotely in real time.

## Related Designs
- 

## Examples
-

## Key Sources
- Trinh GiaKhanh, Ho T. T Binh, Eickhoff Jens C., McAdams Ryan M. (2025). Feasibility of virtual reality-based simulation for neonatal resuscitation training: a pilot study at an international site. Journal of Perinatology. https://doi.org/10.1038/s41372-025-02382-2
