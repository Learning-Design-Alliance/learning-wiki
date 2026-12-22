---
type: strategy
id: complete-color-change-selection-cue
title: Make selected virtual puzzle pieces change color completely rather than relying on transparency to signal selection
description: "A design recommendation from the article's limitations section for virtual assembly interfaces."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
sources:
  - id: patrick-carlson-2014
    resource: "https://doi.org/10.1109/TVCG.2015.2393871"
    title: "Patrick Carlson, Anicia Peters, Stephen B. Gilbert, Judy M. Vance, and Andy Luse. (2014). Virtual Training: Learning Transfer of Assembly Tasks. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2015.2393871"
    author: Patrick Carlson, Anicia Peters, Stephen B. Gilbert, Judy M. Vance, and Andy Luse
---

# Make selected virtual puzzle pieces change color completely rather than relying on transparency to signal selection

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A design recommendation from the article's limitations section for virtual assembly interfaces. The authors made the virtual glove transparent so it would not occlude pieces being manipulated, but "some participants complained that the transparency of the puzzle piece was not as discernable against the transparency of the glove". They therefore recommend that selecting a piece cause "a complete change of color instead of just causing a change in transparency".

## Design Implications

### Context
#### Requirements
- A virtual environment where the manipulated hand representation can occlude pieces, requiring a visible selection state
#### Constraints
- Stated for studies using a transparent virtual glove with haptic manipulation; the authors note a tradeoff between adding functionality absent from the physical world and keeping VR similar to it

### Target Learners
- novice users of desktop VR assembly training environments

### Target Learning Goals
- perceptual identification of the currently manipulated puzzle piece during virtual assembly

## Claims

- [Recall strategies differed by training environment: the physical group reported shape-based recall while the virtual group relied primarily on color](../claims/recall-strategy-shape-versus-color.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Patrick Carlson, Anicia Peters, Stephen B. Gilbert, Judy M. Vance, and Andy Luse. (2014). Virtual Training: Learning Transfer of Assembly Tasks. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2015.2393871
