---
type: design
id: three-module-simulation-curriculum-respiratory-rotation-ajou
title: Three-module simulation curriculum (HFS, SP, VR) in a respiratory medicine rotation
description: "A three-module simulation sequence delivered during a one-week respiratory rotation for fifth-year medical students: HFS using Laerdal's SimMan for an acute respiratory distress scenario in groups of 2–3, SP-based one..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: yu-jihye-2026
    resource: "https://doi.org/10.1186/s12909-026-08634-9"
    title: "Yu Jihye, Lee Sukyung, Kim Mira, Lee Janghoon, Jung Yun Jung. (2026). Evaluating medical students’ engagement and confidence across three simulation-based education methods: standardized patient, high fidelity simulator, and virtual reality. BMC Medical Education. https://doi.org/10.1186/s12909-026-08634-9"
    author: Yu Jihye, Lee Sukyung, Kim Mira, Lee Janghoon, Jung Yun Jung
---

# Three-module simulation curriculum (HFS, SP, VR) in a respiratory medicine rotation

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (4 for, 2 mixed) · 2 studies (2 causal), `q2`–`q3` · 0 of 2 report an effect size · 6 claims rest on one study

## Description
A three-module simulation sequence delivered during a one-week respiratory rotation for fifth-year medical students: HFS using Laerdal's SimMan for an acute respiratory distress scenario in groups of 2–3, SP-based one-on-one interviews with a standardized tuberculosis patient, and VR using Sim-X and Oculus Quest 2 for a sepsis scenario. The article states "The VR-based simulation utilized Sim-X and Oculus Quest 2," and each session was followed by a 30-minute group debriefing with instructor feedback.

## Design Implications

### Context
#### Requirements
- Access to a high-fidelity simulator (Laerdal SimMan), trained standardized patients, and VR equipment (Sim-X and Oculus Quest 2).
- A 30-minute group debriefing including instructor feedback after each simulation session.
#### Constraints
- All students completed the three modalities in the same fixed sequence (HFS → SP → VR), raising the possibility of order effects.
- The three modules targeted different clinical objectives (acute respiratory distress, tuberculosis interview, sepsis), which may confound modality comparisons.

### Target Learners
- Fifth-year medical students (undergraduate medical education)

### Learning Goals
- Identifying signs of acute respiratory distress and recognizing early signs of sepsis
- Focused history-taking, physical examination, and patient-centered communication
- Clinical decision-making and step-by-step clinical reasoning

### Claims

- [Sp Higher Confidence Than Hfs And Vr Three Skills Ajou](../claims/sp-higher-confidence-than-hfs-and-vr-three-skills-ajou.md) [+M]
- [Simulation method showed a significant multivariate effect on engagement and its sub-factors, although no single engagement variable reached significance in univariate analyses](../claims/manova-multivariate-engagement-effect-sp-hfs-vr-ajou.md) [+W]
- [Self-reported engagement, relevance, interest, and flow did not differ significantly across SP-, HFS-, and VR-based simulation modules](../claims/no-univariate-engagement-differences-sp-hfs-vr-ajou.md) [~W]
- [Simulation method showed a significant multivariate effect on clinical performance confidence and its sub-factors](../claims/manova-multivariate-confidence-effect-sp-hfs-vr-ajou.md) [+W]
- [Clinical reasoning confidence did not differ significantly across the SP, HFS, and VR simulation methods](../claims/no-confidence-difference-clinical-reasoning-across-modalities-ajou.md) [~W]
- [Simulation training in VR or HFS significantly improves medical interns' self-reported confidence in managing oxygen desaturation](../claims/vr-hfs-desaturation-confidence-gain.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **HFS respiratory distress scenario** (simulate): [Simulation](../elements/simulation.md). Work through an acute respiratory distress scenario on Laerdal's SimMan in a group of 2–3.
2. **Group debriefing** (reflect): [Debrief](../elements/debrief.md). Examine the session in a 30-minute group debriefing with instructor feedback.
3. **SP tuberculosis interview** (interview): [Simulation](../elements/simulation.md). Conduct a one-on-one focused history-taking interview with a standardized tuberculosis patient.
4. **Group debriefing** (reflect): [Debrief](../elements/debrief.md). Examine the interview in a 30-minute group debriefing with instructor feedback.
5. **VR sepsis scenario** (simulate): [Simulation](../elements/simulation.md). Manage a sepsis scenario in immersive VR using Sim-X and Oculus Quest 2.
6. **Group debriefing** (reflect): [Debrief](../elements/debrief.md). Examine the VR session in a 30-minute group debriefing with instructor feedback.

## Related Designs

- [Pragmatic weekly low-fidelity RCDP curriculum with rotating scenarios covering shared objectives and a formative capstone assessment](rcdp-weekly-icu-rotation-curriculum-pattern.md)

## Examples
-

## Key Sources
- Yu Jihye, Lee Sukyung, Kim Mira, Lee Janghoon, Jung Yun Jung. (2026). Evaluating medical students’ engagement and confidence across three simulation-based education methods: standardized patient, high fidelity simulator, and virtual reality. BMC Medical Education. https://doi.org/10.1186/s12909-026-08634-9
