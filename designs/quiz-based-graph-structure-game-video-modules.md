---
type: design
id: quiz-based-graph-structure-game-video-modules
title: Paired quiz-based graph-structure serious game and equivalent instructional video for basic graph terminology
description: "The article introduces two graph structure education modules teaching the same content: a Unity-built quiz-based serious game and a 10.5-minute PowerPoint video with animation and audio."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: sharmin-2024
    resource: "https://arxiv.org/abs/2307.13637"
    title: "Sharmin, S., Koiler, R., Sadik, R., Bhattacharjee, A., Patre, P. R., Kullu, P., Hohensee, C., Getchell, N., & Barmaki, R. L. (2024). Cognitive Engagement for STEM+C Education: Investigating Serious Game Impact on Graph Structure Learning with fNIRS. https://arxiv.org/abs/2307.13637"
    author: "Sharmin, S., Koiler, R., Sadik, R., Bhattacharjee, A., Patre, P. R., Kullu, P., Hohensee, C., Getchell, N., & Barmaki, R. L"
---

# Paired quiz-based graph-structure serious game and equivalent instructional video for basic graph terminology

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article introduces two graph structure education modules teaching the same content: a Unity-built quiz-based serious game and a 10.5-minute PowerPoint video with animation and audio. Both present "the same figures and options" across seven trials covering graph definition, complete graphs, edges, loops, directed versus undirected graphs, degree, and in-/out-degree. The game adds a timer, sound effects, confetti, clicking, and drag-and-drop, with immediate scored feedback; the video group verbally responded without on-screen interaction or numerical scores.

## Design Implications

### Context
#### Requirements
- Participants with limited or no familiarity with fundamental graph terminologies
- Equivalent content, figures, and session lengths across game and video conditions for comparability
#### Constraints
- The video condition lacked a timer, numerical score, and evaluative feedback, differing from the game condition on these game elements

### Target Learners
- adult graduate students over 18 proficient in English

### Learning Goals
- basic graph structure terminology in STEM+C / computer science education

### Claims
- [Gbl Knowledge Gain Higher Not Significant](../claims/gbl-knowledge-gain-higher-not-significant.md) [+W]
- [Gbl Higher Pfc Hbo Pilot Fnirs](../claims/gbl-higher-pfc-hbo-pilot-fnirs.md) [+W]

## Patterns Used
- [Multimedia Learning](../patterns/multimedia-learning.md): delivering the graph-terminology content in the video condition as narrated animation pairing spoken words with the same figures shown in the game, so both conditions present equivalent words-and-pictures explanations

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Quiz trial** (present): [Quizzes](../elements/quizzes.md). Presents a graph figure with answer options for one of seven terminology topics, identical across the game and video modules.
2. **Interactive answer** (respond): [Learning Mechanic](../elements/learning-mechanic.md). Answers each trial by clicking and drag-and-drop under a timer with sound effects and confetti, or verbally in the video condition.
3. **Scored feedback** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Delivers a score right after each trial response in the game, while the video group gets no numerical scores.

## Related Designs
- 

## Examples
-

## Key Sources
- Sharmin, S., Koiler, R., Sadik, R., Bhattacharjee, A., Patre, P. R., Kullu, P., Hohensee, C., Getchell, N., & Barmaki, R. L. (2024). Cognitive Engagement for STEM+C Education: Investigating Serious Game Impact on Graph Structure Learning with fNIRS. https://arxiv.org/abs/2307.13637. [doi:10.1109/aixvr59861.2024.00032](https://doi.org/10.1109/aixvr59861.2024.00032)
