---
type: design
id: gaze-interactive-assembly-instruction-pupillometry
title: Gaze-interactive digital assembly instruction with concurrent pupillometric logging
description: A digital pictorial assembly instruction in which forward and backward steps are made by gaze dwelling on arrow buttons, while head movements control zooming (leaning forward/backward) and rotation (moving the head si...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: john-paulin-hansen-2018
    resource: "https://doi.org/10.3758/s13428-018-1074-z"
    title: "John Paulin Hansen, Diako Mardanbegi, Florian Biermann, Per Bækgaard. (2018). A gaze interactive assembly instruction with pupillometric recording. Behavior Research Methods, 50, 1723–1733. https://doi.org/10.3758/s13428-018-1074-z"
    author: John Paulin Hansen, Diako Mardanbegi, Florian Biermann, Per Bækgaard
---

# Gaze-interactive digital assembly instruction with concurrent pupillometric logging

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A digital pictorial assembly instruction in which forward and backward steps are made by gaze dwelling on arrow buttons, while head movements control zooming (leaning forward/backward) and rotation (moving the head sideways). The system provides "hands-free gaze dwells as a substitute for finger clicks" and logs view times and pupil size concurrently during a real building task. It was implemented on a low-cost 30-Hz eye tracker attached to a tablet and tested with children in two LEGO toy stores.

## Design Implications

### Context
#### Requirements
- Requires the user's head to stay within the tracker's tracking box; the image blurs when tracking is lost, prompting head repositioning
- Dwell-time activation with visual feedback (600 ms dwell set from a pilot study)
#### Constraints
- Tracking box of approximately x = 30 cm, y = 20 cm and z = 10 cm at 40 cm distance
- Pupil size estimate is returned in arbitrary units with no specified accuracy

### Target Learners
- children aged 6–12 following step-wise pictorial instructions

### Learning Goals
- navigating step-wise pictorial assembly instructions hands-free

### Claims

- [A gaze-interactive assembly instruction was immediately usable by most children in a real-world store setting](../claims/gaze-instruction-immediately-usable-children.md) [+W]
- [Children spent roughly half of the assembly task time attending to the instruction display](../claims/view-time-half-of-assembly-task.md) [+W]
- [Regressions to earlier instruction steps were followed by significantly larger pupil dilation than first visits at most steps](../claims/regressions-pupil-dilation.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Hold tracking** (align): no wiki element named. Keeps the head inside the tracker's tracking box, repositioning when the image blurs.
2. **Dwell to step** (navigate): [Procedural Information](../elements/procedural-information.md). Moves forward and backward through the pictorial assembly steps by gaze-dwelling on arrow buttons.
3. **Head-controlled view** (adjust view): no wiki element named. Leans forward or backward to zoom and moves the head sideways to rotate the instruction image.
4. **Build and log** (perform): no wiki element named. Carries out the real building task while view times and pupil size are logged concurrently.

## Related Designs
- 

## Examples
-

## Key Sources
- John Paulin Hansen, Diako Mardanbegi, Florian Biermann, Per Bækgaard. (2018). A gaze interactive assembly instruction with pupillometric recording. Behavior Research Methods, 50, 1723–1733. https://doi.org/10.3758/s13428-018-1074-z
