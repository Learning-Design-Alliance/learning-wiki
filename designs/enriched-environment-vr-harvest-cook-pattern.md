---
type: design
id: enriched-environment-vr-harvest-cook-pattern
title: "Enriched-environment VR game pattern: culturally familiar rural harvest and cook tasks with operator-adjusted difficulty and errorless learning"
description: "The training program embeds attention and memory tasks in enriched virtual environments representing Korean rural scenery, mimicking \"an environment familiar and comfortable for Korean elderly patients\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: seo-jung-yun-2020
    resource: "https://doi.org/10.2196/18127"
    title: "Seo Jung Yun, Min-Gu Kang, Dongseok Yang, Younggeun Choi, Heejae Kim, Byung-Mo Oh, Han Gil Seo. (2020). Cognitive Training Using Fully Immersive, Enriched Environment Virtual Reality for Patients With Mild Cognitive Impairment and Mild Dementia: Feasibility and Usability Study. JMIR Serious Games. https://doi.org/10.2196/18127"
    author: Seo Jung Yun, Min-Gu Kang, Dongseok Yang, Younggeun Choi, Heejae Kim, Byung-Mo Oh, Han Gil Seo
---

# Enriched-environment VR game pattern: culturally familiar rural harvest and cook tasks with operator-adjusted difficulty and errorless learning

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The training program embeds attention and memory tasks in enriched virtual environments representing Korean rural scenery, mimicking "an environment familiar and comfortable for Korean elderly patients". The harvest game targets sustained, alternating, and selective attention and working memory across four backgrounds; the cook game targets sustained and selective attention, working, spatial, and procedure memory, and executive function via recipes of 11-14 steps. Difficulty, harvest targets, and recipes are selected by the operator based on each participant's performance level, and the cook game uses errorless learning with green visual cues when a step cannot be completed.

## Design Implications

### Context
#### Requirements
- Operator (therapist) adjustment of task type, number, and time limit to each participant's performance level; OT supervision during sessions
#### Constraints
- The program was developed for and tested only with patients with mild cognitive impairment and mild dementia; the article states future studies are warranted in moderate and severe dementia

### Target Learners
- elderly patients with mild cognitive impairment and mild dementia

### Learning Goals
- sustained, alternating, and selective attention; working, spatial, and procedure memory; executive function

### Claims
- [Vr Cognitive Training Feasible Mci Dementia](../claims/vr-cognitive-training-feasible-mci-dementia.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter familiar VR setting** (immerse): no wiki element named. The learner enters an enriched virtual environment of Korean rural scenery that feels familiar and comfortable.
2. **Operator calibration** (calibrate): [Adaptive Difficulty](../elements/adaptive-difficulty.md). The operator adjusts task type, number, and time limit, and selects difficulty, harvest targets, and recipes to the participant's performance level.
3. **Harvest game** (practice attention): [Learning Mechanic](../elements/learning-mechanic.md). The learner carries out harvest tasks across four backgrounds to exercise sustained, alternating, and selective attention and working memory.
4. **Cook game** (practice procedures): [Learning Mechanic](../elements/learning-mechanic.md). The learner works through recipes of 11-14 steps to exercise working, spatial, and procedure memory and executive function.
5. **Errorless cueing** (guide): [Provide guidance](../elements/provide-guidance.md). When the learner cannot complete a recipe step, a green visual cue appears so the cooking task stays errorless.

## Related Designs

- [Enriched-environment VR account: familiar, stimulating virtual environments support mood, comfort, and selective attention in cognitive decline](enriched-environment-vr-mechanism-account.md)

## Examples
-

## Key Sources
- Seo Jung Yun, Min-Gu Kang, Dongseok Yang, Younggeun Choi, Heejae Kim, Byung-Mo Oh, Han Gil Seo. (2020). Cognitive Training Using Fully Immersive, Enriched Environment Virtual Reality for Patients With Mild Cognitive Impairment and Mild Dementia: Feasibility and Usability Study. JMIR Serious Games. https://doi.org/10.2196/18127
