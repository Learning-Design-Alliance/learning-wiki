---
type: design
id: rtvr-instructional-design-framework
title: The RTVR instructional design framework for procedure-focused VR modules using 360-degree video
description: The Radiologic Technology Virtual Reality (RTVR) framework is a three-layer instructional design framework guiding RT educators from learning outcomes to VR activities to small content blocks assembled on a platform s...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: jongwat-cheewakul-2026
    resource: "https://doi.org/10.2196/88735"
    title: "Jongwat Cheewakul, Natee Ina, Pichapat Kanpanluek, Suphalak Khamruang Marshall, Sitthichok Chaichulee. (2026). Virtual Reality–Based Training in Radiologic Technology for Contrast-Enhanced Computed Tomography Brain Imaging: Randomized Controlled Trial. JMIR Formative Research. https://doi.org/10.2196/88735"
    author: Jongwat Cheewakul, Natee Ina, Pichapat Kanpanluek, Suphalak Khamruang Marshall, Sitthichok Chaichulee
---

# The RTVR instructional design framework for procedure-focused VR modules using 360-degree video

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The Radiologic Technology Virtual Reality (RTVR) framework is a three-layer instructional design framework guiding RT educators from learning outcomes to VR activities to small content blocks assembled on a platform such as Spatial.io. It maps each outcome to activities including "concept introduction", "environment orientation", "procedural demonstration", and "reflection prompts", implements them as 360-degree demonstration videos with labeled overlays and pop-up guides, and frames the VR experience with instructor-led prebriefing, debriefing, and formative assessment. It is grounded in constructive alignment, competency-based curriculum design, and cognitive load management, aiming to let educators build VR content "without needing specialist skills".

## Design Implications

### Context
#### Requirements
- Learning outcomes must be identified from the existing curriculum and written as short, observable capabilities tied to clinical competencies.
- Each content block should support a single outcome-activity pair to keep cognitive load manageable.
- A structured prebrief and instructor-led debrief with formative assessment must frame the VR experience.
#### Constraints
- The evaluation targeted declarative knowledge of procedural workflow and does not speak to procedural skill, psychomotor ability, or clinical performance.
- Content editing requires professional video editing software and a 360-degree camera production pipeline.

### Target Learners
- Undergraduate radiologic technology students with no prior clinical training in diagnostic radiology

### Learning Goals
- Declarative knowledge of the sequence and rationale of procedural steps in contrast-enhanced CT brain examination, including patient screening, positioning, contrast administration, and postscan care

### Claims
- [Both Methods Substantial Knowledge Gains Cect](../claims/both-methods-substantial-knowledge-gains-cect.md) [+M]
- [Vr Vs Document No Knowledge Gain Difference Cect](../claims/vr-vs-document-no-knowledge-gain-difference-cect.md) [+M]
- [High Acceptance Satisfaction Validity Vr Module](../claims/high-acceptance-satisfaction-validity-vr-module.md) [+M]

## Patterns Used
- [Video-Based Instruction Cycle](../patterns/video-based-instruction-cycle.md): structures the VR lesson as instructor-led prebriefing before viewing, guided viewing of 360-degree demonstration videos with overlays as the shared input, and debriefing with reflection prompts and formative assessment to consolidate

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prebriefing** (Orient): [Prebriefing](../elements/prebriefing.md). An instructor-led prebrief prepares learners before they enter the VR experience.
2. **Concept introduction** (Introduce): no wiki element named. The module introduces the concepts behind the contrast-enhanced CT brain examination as an outcome-mapped activity.
3. **Environment orientation** (Orient): no wiki element named. Learners are oriented to the virtual radiology environment before the procedure is shown.
4. **Procedural demonstration** (Demonstrate): [Guided Video Viewing](../elements/video-viewing.md). Learners view 360-degree demonstration videos of the procedure, with labeled overlays and pop-up guides giving just-in-time step guidance.
5. **Debriefing with reflection** (Consolidate): no wiki element named. An instructor-led debrief uses reflection prompts to consolidate the procedural knowledge gained in the VR module.
6. **Formative assessment** (Assess): no wiki element named. Formative assessment checks learners' declarative knowledge of the procedural workflow after the VR experience.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)
- [Simulations & Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Jongwat Cheewakul, Natee Ina, Pichapat Kanpanluek, Suphalak Khamruang Marshall, Sitthichok Chaichulee. (2026). Virtual Reality–Based Training in Radiologic Technology for Contrast-Enhanced Computed Tomography Brain Imaging: Randomized Controlled Trial. JMIR Formative Research. https://doi.org/10.2196/88735
