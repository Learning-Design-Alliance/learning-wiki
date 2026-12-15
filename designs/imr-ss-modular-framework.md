---
type: design
id: imr-ss-modular-framework
title: Modular IMR-SS training framework integrating teaching, hands-on practice, and assessment phases
description: "The authors propose a modular curriculum framework for immersive mixed reality surgical self-training that \"tightly integrates teaching, hands-on, and assessment phases, effectively bridging the gap between virtual si..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: qian-he-2025
    resource: "https://doi.org/10.1186/s12909-025-07978-y"
    title: "Qian He, Jiahao Li, Ye Xiao, Jingjing Tian, Ningbo Mao, Sheng Lu, Yu Zhang, Yu Zhao. (2025). An immersive mixed reality surgical self-training system for precise pedicle screw placement: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-07978-y"
    author: Qian He, Jiahao Li, Ye Xiao, Jingjing Tian, Ningbo Mao, Sheng Lu, Yu Zhang, Yu Zhao
---

# Modular IMR-SS training framework integrating teaching, hands-on practice, and assessment phases

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The authors propose a modular curriculum framework for immersive mixed reality surgical self-training that "tightly integrates teaching, hands-on, and assessment phases, effectively bridging the gap between virtual simulation and physical practice." Guided by the Cognitive Affective Model of Immersive Learning, the teaching module follows a Preparation–Exploration–Exercise–Reflection cycle with the procedure decomposed via expert-led cognitive task analysis; the hands-on module pairs patient-specific 3D-printed models with holographic digital twins; the assessment module tracks process errors and breaches, not just final outcomes, and closes the loop with real-time multimodal feedback. The authors argue this structure may explain performance benefits where less structured MR training attempts did not.

## Design Implications

### Context
#### Requirements
- A theory-driven, expert-validated curriculum; expert-defined accuracy and safety thresholds; spatial tracking of instruments and phantom to synchronize virtual and physical contexts
#### Constraints
- Demonstrated for one classic spine procedure; the authors state future work must develop IMR-SSs for more complex surgeries and validate generalizability across procedures

### Target Learners
- novice medical students in surgical skills training

### Learning Goals
- surgical procedural skill acquisition
- safe and accurate instrument handling

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Preparation** (Orient): no wiki element named. Prepares learners with the surgical procedure broken down through expert-led cognitive task analysis.
2. **Exploration** (Explore): no wiki element named. Guides learners through the teaching module's structured exploration of the procedure.
3. **Exercise** (Rehearse): [Practice](../elements/practice.md). Has learners rehearse the procedure in immersive mixed reality as part of the teaching cycle.
4. **Reflection** (Reflect): no wiki element named. Closes the teaching cycle by having learners reflect on their exercise performance.
5. **Hands-on practice** (Transfer): [Simulation](../elements/simulation.md). Lets learners practice on patient-specific physical models synchronized with holographic digital twins.
6. **Assessment and feedback** (Assess): [Assess performance](../elements/assess-performance.md). Tracks process errors and safety breaches against expert thresholds and closes the loop with real-time multimodal feedback.

## Related Designs

- Imr Ss System Element
- [Five-phase guided self-study procedure for higher education](five-phase-guided-self-study-procedure.md)

## Examples
-

## Key Sources
- Qian He, Jiahao Li, Ye Xiao, Jingjing Tian, Ningbo Mao, Sheng Lu, Yu Zhang, Yu Zhao. (2025). An immersive mixed reality surgical self-training system for precise pedicle screw placement: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-07978-y
