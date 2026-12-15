---
type: design
id: puncture-template-btps-training-apparatus
title: Universal 3D-printed puncture template with adjustable navigation frame plus BTPS imaging software as a digital puncture-training apparatus
description: The training apparatus combines two digital components.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: ji-zhe-2024
    resource: "https://doi.org/10.1186/s12909-024-06217-0"
    title: "Ji Zhe, Jiang Yuliang, Sun Haitao, Qiu Bin, Chen Yi, Li Mao, Fan Jinghong, Wang Junjie. (2024). Enhancing puncture skills training with generative AI and digital technologies: a parallel cohort study. BMC Medical Education. https://doi.org/10.1186/s12909-024-06217-0"
    author: Ji Zhe, Jiang Yuliang, Sun Haitao, Qiu Bin, Chen Yi, Li Mao, Fan Jinghong, Wang Junjie
---

# Universal 3D-printed puncture template with adjustable navigation frame plus BTPS imaging software as a digital puncture-training apparatus

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The training apparatus combines two digital components. First, "universally applicable coplanar templates capable of mass production for puncture practices" with guiding holes spaced at 2.5 mm intervals, mounted on a multi-joint navigation frame adjustable to any angle, guiding the needle toward the imaging target. Second, the BTPS planning system developed by Beihang University provides multimodal image fusion, three-dimensional reconstruction, needle-track planning, and quantitative measurements such as needle depth, angle, and proximity to vital structures. Group 2 trained with both; Group 3 added ChatGPT.

## Design Implications

### Context
#### Requirements
- Requires the template affixed to a versatile navigation frame with articulating joints for angle adjustment, and access to the BTPS planning system with CT/MRI data
#### Constraints
- The templates are standardized tools, not individualized 3D-printed models of specific patients

### Target Learners
- Refresher doctors training in CT-guided puncture procedures

### Learning Goals
- Accurate needle trajectory alignment and mastery of CT-guided puncture techniques

### Claims
- [Digital Assisted Skill Scores Post Training](../claims/digital-assisted-skill-scores-post-training.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Plan the track** (Plan): [Provide guidance](../elements/provide-guidance.md). Use the BTPS system to fuse images, reconstruct in 3D, and plan the needle track with quantitative measurements.
2. **Guided puncture practice** (Practice): [Guided Practice](../elements/guided-practice.md). Puncture with the needle guided by the coplanar template mounted on the adjustable navigation frame toward the imaging target.
3. **Post-training skill scoring** (Assess): [Assess performance](../elements/assess-performance.md). Have digital-assisted puncture skill scores measured after training.

## Related Designs
- 

## Examples
-

## Key Sources
- Ji Zhe, Jiang Yuliang, Sun Haitao, Qiu Bin, Chen Yi, Li Mao, Fan Jinghong, Wang Junjie. (2024). Enhancing puncture skills training with generative AI and digital technologies: a parallel cohort study. BMC Medical Education. https://doi.org/10.1186/s12909-024-06217-0
