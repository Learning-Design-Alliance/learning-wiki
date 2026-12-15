---
type: design
id: cork-salt-stratification-jug-apparatus
title: Weighed-down cork and salt-stratified jug apparatus with Tracker/Fiji video analysis
description: "A low-cost instructional apparatus: a wine-bottle cork cut in halves with a 10 mm steel marble embedded (soaked in vinyl glue, glued with ethyl cyanoacrylate, sliced until slightly denser than water), placed in 500 ml..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: marina-carpineti-2021
    resource: "https://arxiv.org/abs/2102.03834"
    title: "Marina Carpineti, Fabrizio Croccolo, and Alberto Vailati. (2021). Levitation, oscillations, and wave propagation in a stratified fluid. https://arxiv.org/abs/2102.03834"
    author: Marina Carpineti, Fabrizio Croccolo, and Alberto Vailati
---

# Weighed-down cork and salt-stratified jug apparatus with Tracker/Fiji video analysis

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A low-cost instructional apparatus: a wine-bottle cork cut in halves with a 10 mm steel marble embedded (soaked in vinyl glue, glued with ethyl cyanoacrylate, sliced until slightly denser than water), placed in 500 ml of tap water with coarse kitchen salt poured unstirred at the bottom. The article notes the choice of "coarse rather than ﬁne salt to avoid its partial dissolution while settling", giving better-defined initial conditions. Rise and oscillations are tracked with the open-source Tracker application after conversion to AVI video with Fiji, calibrated against a measured water height of 6.8 cm.

## Design Implications

### Context
#### Requirements
- A cork of density slightly larger than water; coarse kitchen salt (amounts spanning 10 to 46 g/l); a camera (a smartphone suffices) and video-tracking software
#### Constraints
- Cork density varies slightly between experiments due to moisture content; water temperature is uncontrolled
- The cork's finite size perturbs salt dissolution and process times

### Target Learners
- students from elementary school to undergraduate level

### Learning Goals
- observing levitation in a stratified fluid
- measuring Brunt-Väisälä oscillations and internal gravity waves

### Claims
- Cork Levitation Salt Stratified Water [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set up the stratified-fluid experiment** (prepare): no wiki element named. Place the weighted cork in tap water with coarse salt poured unstirred at the bottom so the stratification is physically visible.
2. **Film the rise and oscillations** (capture): no wiki element named. Record the cork's motion on video using a camera, for which a smartphone suffices.
3. **Convert the footage** (process): no wiki element named. Convert the recorded video to AVI with Fiji so it can be analyzed.
4. **Track the motion** (analyze): [Data Analysis](../elements/data-analysis.md). Track the rise and oscillations in Tracker, calibrating against the measured water height of 6.8 cm.
5. **Measure the oscillations** (quantify): no wiki element named. Read the Brunt-Väisälä oscillations and internal gravity waves out of the tracked motion.

## Related Designs
- 

## Examples
-

## Key Sources
- Marina Carpineti, Fabrizio Croccolo, and Alberto Vailati. (2021). Levitation, oscillations, and wave propagation in a stratified fluid. https://arxiv.org/abs/2102.03834
