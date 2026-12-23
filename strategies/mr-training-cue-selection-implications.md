---
type: strategy
id: mr-training-cue-selection-implications
title: "Design implications for MR remote training systems: prefer volumetric playback for presence, avoid poorly animated avatars, use annotations when presence is unimportant"
description: From their two studies the authors derive design implications for future MR remote training systems.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: sasikumar-p-2021
    resource: "https://doi.org/10.3389/frvir.2021.698523"
    title: "Sasikumar P, Chittajallu S, Raj N, Bai H and Billinghurst M (2021) Spatial Perception Enhancement in Assembly Training Using Augmented Volumetric Playback. Front. Virtual Real. 2:698523. https://doi.org/10.3389/frvir.2021.698523"
    author: Sasikumar P, Chittajallu S, Raj N, Bai H and Billinghurst M
---

# Design implications for MR remote training systems: prefer volumetric playback for presence, avoid poorly animated avatars, use annotations when presence is unimportant

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (4 for, 1 mixed) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 5 claims rest on one study

## Description
From their two studies the authors derive design implications for future MR remote training systems. They recommend volumetric playback where social presence matters, noting it "enhances co-presence and perceived message understanding"; that volumetric playback reduces stress and increases usability compared with traditional full-body representation without significant performance loss; that full-bodied avatar representation is not recommended unless well animated, since unnatural movements lead to distraction and increased mental workload; and that simple annotations can significantly improve performance when social presence is not important.

## Design Implications

### Context
#### Requirements
- Volumetric playback requires adequate computational resources and accurate spatial alignment of recordings to the workspace
#### Constraints
- The studies focused specifically on engine assembly with university-student participants in their mid-30s or younger; results may differ for general tasks or older demographics, and participants had been shown how to perform each task beforehand

### Target Learners
- novice trainees in MR-supported remote assembly and maintenance training

### Target Learning Goals
- completing physical assembly tasks accurately while maintaining co-presence with a remote instructor

## Claims

- [System usability was above average in all cue conditions except the avatar condition, with volumetric playback rated highest](../claims/sus-above-average-except-avatar.md) [+W]
- [Volumetric playback was faster than the avatar cue but slower than annotation and hand gesture cues for task completion time](../claims/volumetric-faster-than-avatar-slower-than-nonembodied.md) [+W]
- [Volumetric playback induced the highest co-presence and perceived message understanding among the four instruction cues in MR assembly training](../claims/volumetric-playback-highest-co-presence.md) [+W]
- [Volumetric playback significantly reduced mental workload, effort, and frustration compared with the avatar cue, but not compared with non-embodied cues](../claims/volumetric-reduced-workload-versus-avatar.md) [+W]
- [Degree of concern for eye contact during playback differs by condition: video on a monitor drew significantly more attention than either avatar condition](../claims/playback-attention-eye-contact-condition-differences.md) [~W]

## Related Strategies

- [Improve VR simulation realism by adding dynamic elements, animated avatars, and improved rendering](vr-realism-dynamic-avatars-rendering-strategy.md)
- [Prioritize exaggerated, easy-to-read avatar emotional expressions over lifelike realism in communication-training avatars](favor-expressive-over-lifelike-avatar-expressions.md)

## Examples
-

## Key Sources
- Sasikumar P, Chittajallu S, Raj N, Bai H and Billinghurst M (2021) Spatial Perception Enhancement in Assembly Training Using Augmented Volumetric Playback. Front. Virtual Real. 2:698523. https://doi.org/10.3389/frvir.2021.698523
