---
type: design
id: quantum-eraser-quilt
title: Quantum interactive learning tutorial (QuILT) on a quantum eraser using a Mach-Zehnder Interferometer with single photons
description: A quantum interactive learning tutorial (QuILT) on a quantum eraser for students in upper-level quantum mechanics.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: emily-marshman-and-chandralekha-singh-2014
    resource: "https://doi.org/10.1119/perc.2014.pr.040"
    title: "Emily Marshman and Chandralekha Singh. (2014). Developing an Interactive Tutorial on a Quantum Eraser. 2014 PERC Proceedings. https://doi.org/10.1119/perc.2014.pr.040"
    author: Emily Marshman and Chandralekha Singh
---

# Quantum interactive learning tutorial (QuILT) on a quantum eraser using a Mach-Zehnder Interferometer with single photons

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A quantum interactive learning tutorial (QuILT) on a quantum eraser for students in upper-level quantum mechanics. It "uses a guided approach to learning" and "adapts existing visualization tools to help students build physical intuition about quantum phenomena." A computer simulation lets students "manipulate the MZI setup to predict and observe what happens at the detectors for different setups," and the tutorial addresses difficulties with single-photon interference, polarizers as measurement devices, and erasure of which-path information.

## Design Implications

### Context
#### Requirements
- Includes a warm-up with background information about the MZI setup and pre-/posttests to be given before and after the QuILT
- Makes use of a computer simulation in which students can manipulate the MZI setup to predict and observe what happens at the detectors
- Versions were iterated with three physics faculty members and administered to graduate and upper-level undergraduate students to check that questions were unambiguously interpreted
#### Constraints
- Students make simplifying assumptions about the MZI setup, e.g., all optical elements are ideal, polarizers are absorbing, and the beam-splitters are infinitesimally thin with no phase shift
- Designed for students in upper-level quantum mechanics

### Target Learners
- upper-level undergraduate quantum mechanics students
- first-year graduate quantum mechanics students

### Learning Goals
- reason about which-path information and its erasure in a Mach-Zehnder Interferometer
- apply quantum principles such as wave-particle duality, interference of a single photon with itself, and collapse of a quantum state upon measurement

### Claims
- [Quantum Eraser Quilt Normalized Gain 0 72](../claims/quantum-eraser-quilt-normalized-gain-0-72.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pretest** (assess baseline): [Assess performance](../elements/assess-performance.md). Gauges students' incoming understanding before the QuILT begins.
2. **Warm-up** (prepare): [Advance Organizers](../elements/advance-organizers.md). Provides background information about the MZI setup before the tutorial proper.
3. **Guided tutorial** (guide): [Guided Inquiry](../elements/guided-inquiry.md). Walks students through quantum eraser ideas using adapted visualization tools to build physical intuition.
4. **Predict and observe** (explore): [Simulation](../elements/simulation.md). Students manipulate the MZI setup to predict and observe what happens at the detectors for different setups.
5. **Address difficulties** (remediate): no wiki element named. Confronts known difficulties with single-photon interference, polarizers, and erasure of which-path information.
6. **Posttest** (measure gain): [Assess performance](../elements/assess-performance.md). Checks what students learned after completing the QuILT.

## Related Designs
- 

## Examples
-

## Key Sources
- Emily Marshman and Chandralekha Singh. (2014). Developing an Interactive Tutorial on a Quantum Eraser. 2014 PERC Proceedings. https://doi.org/10.1119/perc.2014.pr.040
