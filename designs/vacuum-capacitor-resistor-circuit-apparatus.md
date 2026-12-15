---
type: design
id: vacuum-capacitor-resistor-circuit-apparatus
title: Vacuum capacitor-resistor circuit apparatus for revealing non-exponential decay
description: "A first-year-style RC circuit revised for accuracy: \"The RC circuit shown in fig."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: frank-v-kowalski-2024
    resource: "https://arxiv.org/abs/2401.13131"
    title: "Frank V. Kowalski. (2024). The process of constructing new knowledge: an undergraduate laboratory exercise facilitated by a vacuum capacitor-resistor circuit. arXiv. https://arxiv.org/abs/2401.13131"
    author: Frank V. Kowalski
---

# Vacuum capacitor-resistor circuit apparatus for revealing non-exponential decay

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A first-year-style RC circuit revised for accuracy: "The RC circuit shown in fig. 1 consists of a parallel resistor and a vacuum capacitor with C = 2.789 nF (Comet model CFMN-2800BAC/8-DE-G)," energized by a 98 V power supply and disconnected with a mechanical switch. A Keysight 34465A digital voltmeter collected all the data shown, providing the resolution needed to illustrate deviations from single exponential decay.

## Design Implications

### Context
#### Requirements
- A digital voltmeter with resolution beyond a typical 8-bit laboratory oscilloscope (a Keysight 34465A was used to collect all the data shown here)
#### Constraints
- A major issue in acquiring data that is precise and valid is associated with the small capacitance values that are found in vacuum or air capacitors

### Target Learners
- undergraduate physics laboratory students

### Learning Goals
- collecting valid and repeatable data
- testing scientific models against measurements

### Claims
- Rc Decay Deviates Single Exponential Kirchhoff [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Energize the circuit** (energize): no wiki element named. Energize the parallel resistor–vacuum capacitor circuit with a 98 V power supply.
2. **Disconnect to decay** (discharge): no wiki element named. Open the mechanical switch so the vacuum capacitor discharges through the resistor.
3. **Record high-resolution data** (collect data): no wiki element named. Collect valid, repeatable decay data with a digital voltmeter whose resolution exceeds a typical lab oscilloscope.
4. **Reveal non-exponential decay** (test model): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Test the single-exponential model against the measurements to illustrate deviations from it.

## Related Designs
- 

## Examples
-

## Key Sources
- Frank V. Kowalski. (2024). The process of constructing new knowledge: an undergraduate laboratory exercise facilitated by a vacuum capacitor-resistor circuit. arXiv. https://arxiv.org/abs/2401.13131
