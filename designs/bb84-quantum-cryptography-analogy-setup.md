---
type: design
id: bb84-quantum-cryptography-analogy-setup
title: Low-cost BB84 quantum cryptography analogy setup for hands-on quantum key distribution labs
description: "A hands-on quantum key distribution teaching apparatus using the BB84 protocol, built from Thorlabs components for \"a bit less than$4,000\" and called \"the quantum cryptography analogy setup\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: fargol-seifollahi-and-chandralekha-singh-2025
    resource: "https://arxiv.org/abs/2510.00150"
    title: "Fargol Seifollahi and Chandralekha Singh. (2025). Preparing students for the quantum information revolution: Interdisciplinary teaching, curriculum development, and advising in quantum information science and engineering. https://arxiv.org/abs/2510.00150"
    author: Fargol Seifollahi and Chandralekha Singh
---

# Low-cost BB84 quantum cryptography analogy setup for hands-on quantum key distribution labs

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 qualitative), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A hands-on quantum key distribution teaching apparatus using the BB84 protocol, built from Thorlabs components for "a bit less than$4,000" and called "the quantum cryptography analogy setup". A pulsed laser with two detectors after a beam splitter "simulates as if it was single photon" detection. Students "get the experience of really using the protocol to distribute the key between 2 parties", then see how an eavesdropper scrambles the key and can be detected by comparing their parts of the key.

## Design Implications

### Context
#### Requirements
- Commercially available Thorlabs optics components (pulsed laser, beam splitter, detectors) assembled into the analogy setup.
#### Constraints
- The setup uses "a pulsed laser and it's not single photon detectors"; single-photon detection is only simulated, which the educator says students doing demonstrations do not mind.

### Target Learners
- undergraduate students in QISE courses

### Learning Goals
- hands-on experience with quantum key distribution via the BB84 protocol, including eavesdropper detection

### Claims
- [Hands On Crypto Setup Improved Retention](../claims/hands-on-crypto-setup-improved-retention.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Run the analogy setup** (simulate): [Concrete Modeling](../elements/concrete-modeling.md). Operate the pulsed-laser, beam-splitter, and detector apparatus that simulates single-photon detection.
2. **Distribute the key** (practice): [Simulation](../elements/simulation.md). Use the BB84 protocol hands-on to distribute a key between 2 parties.
3. **Eavesdropper scrambles the key** (disrupt): no wiki element named. See how an eavesdropper scrambles the distributed key.
4. **Detect the eavesdropper** (verify): [Data Analysis](../elements/data-analysis.md). Compare their parts of the key to detect the eavesdropper.

## Related Designs
- 

## Examples
-

## Key Sources
- Fargol Seifollahi and Chandralekha Singh. (2025). Preparing students for the quantum information revolution: Interdisciplinary teaching, curriculum development, and advising in quantum information science and engineering. https://arxiv.org/abs/2510.00150
