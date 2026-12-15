---
type: design
id: ai-guided-learning-cui-framework
title: "AI-Guided Learning: integrated support for the Consume-Understand-Imitate cycle"
description: "The dissertation proposes AI-Guided Learning, an integrated approach in which deep learning systems provide adaptive support at each of three interrelated stages of learning from audio and video: Consume (efficient co..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: kazuki-kawamura-2025
    resource: "https://arxiv.org/abs/2608.08990"
    title: "Kazuki Kawamura. (2025). AI-Guided Learning: Research on Knowledge and Skill Acquisition Support Methods Using Deep Learning Audio-Video Processing Techniques. Doctoral dissertation, The University of Tokyo. https://arxiv.org/abs/2608.08990"
    author: Kazuki Kawamura
---

# AI-Guided Learning: integrated support for the Consume-Understand-Imitate cycle

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The dissertation proposes AI-Guided Learning, an integrated approach in which deep learning systems provide adaptive support at each of three interrelated stages of learning from audio and video: Consume (efficient content consumption), Understand (deep comprehension), and Imitate (skill acquisition). The author states the framework "provides necessary support at each stage as learners progress through three interconnected phases" and stresses that AI functions as a guide that reduces cognitive load while maintaining learner autonomy, rather than automating tasks wholesale. Three subsystems (AIxSpeed, FastPerson, Profy) instantiate the stages.

## Design Implications

### Context
#### Requirements
- Deep learning models capable of extracting features from audio, video, and text streams for each stage
- Coordination among subsystems so learners can move cyclically between stages
#### Constraints
- The author notes the CUI model is an organizing framework proposed in the dissertation rather than an empirically established sequence
- Current limitations include the need for long-term effect validation and extension beyond audio-visual domains

### Target Learners
- Self-directed online learners of long-form audio and video content
- Second-language learners practicing pronunciation

### Learning Goals
- Efficient consumption of long-form audio-visual content
- Deep comprehension of lecture content
- Skill acquisition through imitation of expert models

### Claims
- [Aixspeed Adaptive Playback Higher Listenability](../claims/aixspeed-adaptive-playback-higher-listenability.md) [+M]
- [Fastperson Halves Viewing Time No Quiz Loss](../claims/fastperson-halves-viewing-time-no-quiz-loss.md) [+M]
- [Profy Intelligibility Gain Over Elicited Imitation](../claims/profy-intelligibility-gain-over-elicited-imitation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Consume** (Efficient consumption): [Adaptive Learning](../elements/adaptive-learning.md). AIxSpeed adaptively adjusts playback so learners consume long-form audio and video efficiently.
2. **Understand** (Deep comprehension): no wiki element named. FastPerson supports deep comprehension of lecture content while cutting viewing time.
3. **Imitate** (Skill acquisition): [Expert Modeling](../elements/expert-modeling.md). Profy has second-language learners practice pronunciation by imitating expert models.

## Principles Applied
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Kazuki Kawamura. (2025). AI-Guided Learning: Research on Knowledge and Skill Acquisition Support Methods Using Deep Learning Audio-Video Processing Techniques. Doctoral dissertation, The University of Tokyo. https://arxiv.org/abs/2608.08990
