---
type: design
id: pbl-vr-apparel-fit-correction-module
title: PBL-VR desktop training module for apparel fit correction
description: A desktop VR training module built in Unity using garment simulations exported from Clo3D, teaching apparel fit correction through five iterative problem-solving tasks on a sleeveless top, slacks, a full-sleeve t-shir...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: galada-2025
    resource: "https://doi.org/10.1371/journal.pone.0311587"
    title: "Galada, Aditi and Baytar, Fatma. (2025). Design and evaluation of a problem-based learning VR module for apparel fit correction training. PLoS One. https://doi.org/10.1371/journal.pone.0311587"
    author: Galada, Aditi and Baytar, Fatma
---

# PBL-VR desktop training module for apparel fit correction

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A desktop VR training module built in Unity using garment simulations exported from Clo3D, teaching apparel fit correction through five iterative problem-solving tasks on a sleeveless top, slacks, a full-sleeve t-shirt, a sleeveless dress, and a skirt. For each fit issue users see "a brief explanation of the garment fit issue that needs to be rectified" and choose among "three potential pattern modification options one of which would correct the fit issue," with immediate audio-visual feedback explaining why a pattern change corrected the fit. It was designed following Experiential Learning Theory, Constructivist Learning Theory, and PBL theory, and was refined via a five-person expert pilot panel.

## Design Implications

### Context
#### Requirements
- Learners need an introductory understanding of interpreting folds and draglines, so the module begins with an explanation of how draglines and folds originate and a short video on recognizing fit issues, plus a tutorial task on navigation
#### Constraints
- The prototype did not allow participants to manipulate the fabric of the garment due to constraints within the Unity platform
- The module shows the change in garment simulation only when the user selects the right pattern modification option
- Authors state it can supplement but not replace physical garment fitting practice

### Target Learners
- Novice apparel design students and college students without prerequisite patternmaking knowledge

### Learning Goals
- Apparel fit correction skills
- Apparel spatial visualization skills
- Understanding of body-to-pattern relationships for varied body shapes

### Claims
- [Pbl Vr Improves Spatial Visualization Fit Correction](../claims/pbl-vr-improves-spatial-visualization-fit-correction.md) [+M]
- [Participants Perceive Pbl Vr As Supplement Not Replacement](../claims/participants-perceive-pbl-vr-as-supplement-not-replacement.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Orient to fit cues** (prepare): [Provide guidance](../elements/provide-guidance.md). Builds novice ability to read draglines and folds and to navigate the VR module before any fit task.
2. **Meet the fit issue** (present problem): [Problem Scenario](../elements/problem-scenario.md). Shows the learner the specific garment fit issue that needs to be rectified.
3. **Choose a pattern fix** (decide): [Decision-Making](../elements/decision-making.md). Asks the learner to select the pattern modification option that would correct the fit.
4. **Hear why it worked** (feedback): [Immediate Feedback](../elements/immediate-feedback.md). Delivers audio-visual explanation of why the chosen pattern change corrected the fit.
5. **Repeat across garments** (practice): [Practice](../elements/practice.md). Cycles the problem-choose-feedback loop through five garments from sleeveless top to skirt.

## Related Designs
- 

## Examples
-

## Key Sources
- Galada, Aditi and Baytar, Fatma. (2025). Design and evaluation of a problem-based learning VR module for apparel fit correction training. PLoS One. https://doi.org/10.1371/journal.pone.0311587
