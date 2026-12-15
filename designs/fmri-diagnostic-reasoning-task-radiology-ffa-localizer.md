---
type: design
id: fmri-diagnostic-reasoning-task-radiology-ffa-localizer
title: fMRI diagnostic-reasoning task with FFA-localizer runs for radiological expertise
description: "A task and scanning protocol built for the scanner: \"66 radiographs were extracted from an existing teaching file\" for the diagnostic-reasoning runs, each trial presenting the radiograph for 2s or 10s, followed by a 1..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-22
sources:
  - id: kok-ellen-m-2021
    resource: "https://doi.org/10.1371/journal.pone.0256849"
    title: "Kok Ellen M., Sorger Bettina, van Geel Koos, Gegenfurtner Andreas, van Merriënboer Jeroen J. G., Robben Simon G. F., de Bruin Anique B. H. (2021). Holistic processing only? The role of the right fusiform face area in radiological expertise. PLoS ONE. https://doi.org/10.1371/journal.pone.0256849"
    author: Kok Ellen M., Sorger Bettina, van Geel Koos, Gegenfurtner Andreas, van Merriënboer Jeroen J. G., Robben Simon G. F., de Bruin Anique B. H
---

# fMRI diagnostic-reasoning task with FFA-localizer runs for radiological expertise

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A task and scanning protocol built for the scanner: "66 radiographs were extracted from an existing teaching file" for the diagnostic-reasoning runs, each trial presenting the radiograph for 2s or 10s, followed by a 1s scrambled mask and a yes/no diagnostic question. Two FFA-localization runs (45 face and 45 object images in alternating 30s blocks) identified individual right-FFA ROIs before the diagnostic task. The yes/no button-box format eliminated speech-related motion artifacts while capturing diagnostic reasoning during image presentation.

## Design Implications

### Context
#### Requirements
- Individual right FFA ROIs must be defined with an established functional localizer; ROIs of at least 20 voxels were required
#### Constraints
- Radiographs were all abnormal and were presented twice (short runs first), so the order of short- and long-presentation runs could not be counterbalanced and order or novelty effects were possible

### Target Learners
- laypeople without radiology experience
- radiologists in training (residents and fellows)

### Learning Goals
- visual diagnostic expertise in radiograph interpretation

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **FFA localization** (localize): no wiki element named. Identify each learner's right-FFA ROI with alternating face and object image blocks before the diagnostic task.
2. **Diagnostic-reasoning runs** (assess): [Assess performance](../elements/assess-performance.md). Present each abnormal radiograph for 2s or 10s (short runs first), then a scrambled mask, and record a yes/no diagnostic judgment by button box.

## Related Designs
- 

## Examples
-

## Key Sources
- Kok Ellen M., Sorger Bettina, van Geel Koos, Gegenfurtner Andreas, van Merriënboer Jeroen J. G., Robben Simon G. F., de Bruin Anique B. H. (2021). Holistic processing only? The role of the right fusiform face area in radiological expertise. PLoS ONE. https://doi.org/10.1371/journal.pone.0256849
