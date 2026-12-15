---
type: design
id: three-step-bilayer-lab-progression
title: Three-step progressive lab session from model RC circuit to single-channel recording
description: "The laboratory session is divided into three successive steps corresponding to a progressive approach of the topic: Step 1 has students compute and measure capacitive and resistive currents for a model RC circuit; Ste..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: vadim-shlyonsky-2014
    resource: "https://arxiv.org/abs/1403.7439"
    title: "Vadim Shlyonsky, Freddy Dupuis & David Gall. (2014). The OpenPicoAmp: an open-source planar lipid bilayer amplifier for hands-on learning of neuroscience. arXiv. https://arxiv.org/abs/1403.7439"
    author: "Vadim Shlyonsky, Freddy Dupuis & David Gall"
---

# Three-step progressive lab session from model RC circuit to single-channel recording

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The laboratory session is divided into three successive steps corresponding to a progressive approach of the topic: Step 1 has students compute and measure capacitive and resistive currents for a model RC circuit; Step 2 has them form a lipid bilayer and measure its capacitance and resistance, showing it is electrically equivalent to an RC circuit; Step 3 has them record gramicidin A unitary currents, observing that certain molecules form pores acting as electrical switches at the molecular level. Each step is framed by a guiding question and explicit learning goals in the student hand-out.

## Design Implications

### Context
#### Requirements
- A brief 15-20 minute introductory lecture on membrane electrical properties and voltage clamp; one instructor for two groups of two students is described as an optimal configuration
#### Constraints
- The session typically lasts four hours and requires one bilayer setup per pair of students

### Target Learners
- undergraduate medical students in basic neuroscience training

### Learning Goals
- understanding the membrane as a leaky capacitor (RC circuit)
- understanding negative feedback in voltage clamp
- observing single-molecule ionic channel function

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introductory lecture** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). Briefly presents membrane electrical properties and voltage clamp before the hands-on steps.
2. **Step 1: model RC circuit** (ground): [Experimentation](../elements/experimentation.md). Compute and measure capacitive and resistive currents for a model RC circuit.
3. **Step 2: lipid bilayer** (bridge): [Experimentation](../elements/experimentation.md). Form a lipid bilayer and measure its capacitance and resistance, showing it is electrically equivalent to an RC circuit.
4. **Step 3: single-channel recording** (extend): [Experimentation](../elements/experimentation.md). Record gramicidin A unitary currents, observing pores acting as electrical switches at the molecular level.

## Related Designs
- 

## Examples
-

## Key Sources
- Vadim Shlyonsky, Freddy Dupuis & David Gall. (2014). The OpenPicoAmp: an open-source planar lipid bilayer amplifier for hands-on learning of neuroscience. arXiv. https://arxiv.org/abs/1403.7439
