---
type: design
id: 360vr-hp-learning-module-element
title: 360° VR history taking and physical examination learning module with worked-out samples and self-explanation prompts
description: A 10-minute immersive 360° video module teaching history taking (static camera) and physical examination (dynamic camera) of the head and neck, viewed through an HMD (Vive VR headset).
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: hsin-2023
    resource: "https://doi.org/10.1007/s10055-022-00688-6"
    title: "Hsin, L.-J., Chao, Y.-P., Chuang, H.-H., Kuo, T. B. J., Yang, C. C. H., Huang, C.-G., Kang, C.-J., Lin, W.-N., Fang, T.-J., Li, H.-Y., & Lee, L.-A. (2023). Mild simulator sickness can alter heart rate variability, mental workload, and learning outcomes in a 360° virtual reality application for medical education: a post hoc analysis of a randomized controlled trial. Virtual Reality. https://doi.org/10.1007/s10055-022-00688-6"
    author: "Hsin, L.-J., Chao, Y.-P., Chuang, H.-H., Kuo, T. B. J., Yang, C. C. H., Huang, C.-G., Kang, C.-J., Lin, W.-N., Fang, T.-J., Li, H.-Y., & Lee, L.-A"
---

# 360° VR history taking and physical examination learning module with worked-out samples and self-explanation prompts

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A 10-minute immersive 360° video module teaching history taking (static camera) and physical examination (dynamic camera) of the head and neck, viewed through an HMD (Vive VR headset). The developers followed "The principles of designing effective instruction (Morrison et al 2013)" and report that "Worked-out samples (Renkl et al 1998) and self-explanation prompts ([Chi et al 1989](https://doi.org/10.1207/s15516709cog1302_1)) were used to reinforce the VR learning." Students could review the instructor's demonstrations from a first-person perspective at any time and as many times as they wished. The video was 3840 × 2160 pixels at 30 frames/s with in-camera stitching and spherical stabilization.

## Design Implications

### Context
#### Requirements
- An HMD and accompanying courseware developed in Unity for arbitrary review of the immersive video
- High-resolution video; the team's pre-pilot workups found a low resolution of 1920 × 960 pixels could induce moderate-to-severe SS
#### Constraints
- Only the 360° VR video participants experienced simulator sickness; none of the 2D VR video participants had SS in the original trial

### Target Learners
- novice undergraduate medical students in otorhinolaryngology-head and neck surgery

### Learning Goals
- history taking and physical examination knowledge and competency

### Claims
- [Mild Ss 36 Percent Larger Vlf Tp 360Vr](../claims/mild-ss-36-percent-larger-vlf-tp-360vr.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Immersive 360° viewing** (input): [Guided Video Viewing](../elements/video-viewing.md). Watch the 10-minute 360° video of head-and-neck history taking and physical examination through the Vive HMD.
2. **Worked demonstration review** (modeling): no wiki element named. Replay the instructor's first-person worked demonstrations at any time, as many times as wished.
3. **Self-explanation** (consolidation): no wiki element named. Answer self-explanation prompts that reinforce what the VR demonstrations taught.

## Related Designs
- 

## Examples
-

## Key Sources
- Hsin, L.-J., Chao, Y.-P., Chuang, H.-H., Kuo, T. B. J., Yang, C. C. H., Huang, C.-G., Kang, C.-J., Lin, W.-N., Fang, T.-J., Li, H.-Y., & Lee, L.-A. (2023). Mild simulator sickness can alter heart rate variability, mental workload, and learning outcomes in a 360° virtual reality application for medical education: a post hoc analysis of a randomized controlled trial. Virtual Reality. https://doi.org/10.1007/s10055-022-00688-6
