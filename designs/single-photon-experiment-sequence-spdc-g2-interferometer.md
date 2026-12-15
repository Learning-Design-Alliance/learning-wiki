---
type: design
id: single-photon-experiment-sequence-spdc-g2-interferometer
title: "Single-photon experiment sequence: SPDC, second-order correlation parameter, and single-photon interferometer with quantum eraser"
description: A sequence of three quantum optics experiments, commonly used together in undergraduate courses to demonstrate particle-wave duality of photons, all using a similar apparatus.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: victoria-borish-and-h-j-lewandowski-2025
    resource: "https://arxiv.org/abs/2407.00274"
    title: "Victoria Borish and H. J. Lewandowski. (2025). Student reasoning about quantum mechanics while working with physical experiments. https://arxiv.org/abs/2407.00274"
    author: Victoria Borish and H. J. Lewandowski
---

# Single-photon experiment sequence: SPDC, second-order correlation parameter, and single-photon interferometer with quantum eraser

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A sequence of three quantum optics experiments, commonly used together in undergraduate courses to demonstrate particle-wave duality of photons, all using a similar apparatus. In the first, "students set up detectors that measure pairs of entangled photons created by the process of spontaneous parametric down-conversion (SPDC)". The second uses the entangled pairs as a heralded single-photon source and a beam splitter to measure the second-order correlation parameter g(2), distinguishing quantum anti-correlation from classical correlation. The third sends heralded single photons through a Mach-Zehnder interferometer and finishes with a quantum eraser using half-wave plates and a 45-degree polarizer.

## Design Implications

### Context
#### Requirements
- A 405 nm laser, non-linear crystal, two or three detectors, coincidence-counting electronics, a LabVIEW computer interface, and for the third experiment a Mach-Zehnder interferometer with a piezo-actuated mirror, half-wave plates, and polarizers.
#### Constraints
- In this study the experiments were implemented outside of a course setting with lab guides adjusted to the researchers' logistical constraints.

### Target Learners
- upper-division undergraduate physics students
- students in beyond-first-year lab courses

### Learning Goals
- understanding particle-wave duality of photons
- distinguishing quantum from classical models of light
- single-photon interference

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **SPDC entangled-pair detection** (observe entanglement): [Experimentation](../elements/experimentation.md). Students set up detectors to measure pairs of entangled photons created by spontaneous parametric down-conversion.
2. **g(2) correlation measurement** (distinguish models): no wiki element named. Learners use the entangled pairs as a heralded single-photon source with a beam splitter to measure g(2) and distinguish quantum anti-correlation from classical correlation.
3. **Single-photon interferometry** (observe interference): [Experimentation](../elements/experimentation.md). Learners send heralded single photons through a Mach-Zehnder interferometer with a piezo-actuated mirror.
4. **Quantum eraser** (which-path erasure): [Experimentation](../elements/experimentation.md). Learners finish the sequence with a quantum eraser using half-wave plates and a 45-degree polarizer.

## Related Designs
- 

## Examples
-

## Key Sources
- Victoria Borish and H. J. Lewandowski. (2025). Student reasoning about quantum mechanics while working with physical experiments. https://arxiv.org/abs/2407.00274
