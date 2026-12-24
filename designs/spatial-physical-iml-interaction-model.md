---
type: design
id: spatial-physical-iml-interaction-model
title: Spatial-physical interaction as an approach to interactive machine learning that maps sounds to device actions through position on a mat
description: "The article proposes a spatial-physical interaction model for IML in which \"the paper mat creates defined interaction zones that map to specific ML functions, allowing users to 'program' the device's behavior through..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: wataru-kawabe-2025
    resource: "https://arxiv.org/abs/2508.00252"
    title: "Wataru Kawabe, Hiroto Fukuda, Akihisa Shitara, Yuri Nakao, and Yusuke Sugano. (2025). TofuML: A Spatio-Physical Interactive Machine Learning Device for Interactive Exploration of Machine Learning for Novices. https://arxiv.org/abs/2508.00252"
    author: Wataru Kawabe, Hiroto Fukuda, Akihisa Shitara, Yuri Nakao, and Yusuke Sugano
---

# Spatial-physical interaction as an approach to interactive machine learning that maps sounds to device actions through position on a mat

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes a spatial-physical interaction model for IML in which "the paper mat creates defined interaction zones that map to specific ML functions, allowing users to 'program' the device's behavior through physical positioning". Unlike prior systems that use spatial interaction mainly for data exploration, TofuML lets users define output actions through spatial positioning, physically mapping input sounds to output actions in space. The authors argue this creates "a direct, tangible connection between user actions and ML concepts."

## Design Implications

### Context
#### Requirements
- Accurate absolute-position sensing (an optical sensor reading a pattern printed on the mat) and autonomous mobility of the device
- Real-time sound processing and classification within the interaction loop
#### Constraints
- The approach targets introductory ML experiences; the device's output actions are limited to a fixed set on the mat
- Approximately 3 seconds of delay between recording and action output

### Target Learners
- general non-expert users
- novices without electronic-device experience

### Learning Goals
- understanding data collection, training, and inference
- engaging creatively with ML concepts

### Claims
- [Physical Embodiment Engagement And Frustration](../claims/physical-embodiment-engagement-and-frustration.md) [+M]
- [Novices Realize Data Quality Quantity Matters](../claims/novices-realize-data-quality-quantity-matters.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Wataru Kawabe, Hiroto Fukuda, Akihisa Shitara, Yuri Nakao, and Yusuke Sugano. (2025). TofuML: A Spatio-Physical Interactive Machine Learning Device for Interactive Exploration of Machine Learning for Novices. https://arxiv.org/abs/2508.00252
