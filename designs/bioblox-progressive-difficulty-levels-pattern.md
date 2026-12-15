---
type: design
id: bioblox-progressive-difficulty-levels-pattern
title: Progressive level difficulty adding charges, motion, rotation and gravity
description: "The game's level structure increases difficulty by layering molecular-science-relevant complications onto the docking task."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: frederic-fol-leymarie-2022
    resource: "https://arxiv.org/abs/2204.12425"
    title: "Frederic Fol Leymarie, William Latham, Guido Salimbeni, Suhail A. Islam, Christopher Reynolds, Charlie Cook, Luis Armas Suarez, Richard Leinfellner, and Michael J. E. Sternberg. (2022). Bioblox 2.5D — Developing an Educational Game Based on Protein Docking. https://arxiv.org/abs/2204.12425"
    author: Frederic Fol Leymarie, William Latham, Guido Salimbeni, Suhail A. Islam, Christopher Reynolds, Charlie Cook, Luis Armas Suarez, Richard Leinfellner, and Michael J. E. Sternberg
---

# Progressive level difficulty adding charges, motion, rotation and gravity

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The game's level structure increases difficulty by layering molecular-science-relevant complications onto the docking task. 'There are currently 7 levels each with several rounds (or sub-levels)'; the first two levels are tutorial-based with one protein and hidden charges, then charges become visible and candidate counts grow, with the last level offering 4 possible candidates. Later levels add proteins moving on their own and a gravity effect pushing candidates toward the bottom, which the authors say 'reinforce[s] the peculiar physics and stochastic element that can be observed in nature in molecular interactions.'

## Design Implications

### Context
#### Requirements
- A pool of protein pairs from the PDB (the article lists ten protein pairs currently in use) so that levels with more unique proteins and candidates can be populated
#### Constraints
- 

### Target Learners
- teenagers between 13 and 17 years of age

### Learning Goals
- molecular interaction dynamics, shape and charge matching, and docking difficulty

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Tutorial docking** (onboard): [Guided Practice](../elements/guided-practice.md). Works through tutorial-based docking rounds with one protein while charges stay hidden.
2. **Visible charges** (raise challenge): [Simulation](../elements/simulation.md). Docks proteins as charges become visible and the pool of candidates grows.
3. **Moving proteins** (add motion): [Simulation](../elements/simulation.md). Docks proteins that now move on their own.
4. **Gravity effect** (add stochasticity): [Simulation](../elements/simulation.md). Docks under a gravity effect pushing candidates toward the bottom.
5. **Final candidates** (culminate): [Simulation](../elements/simulation.md). Picks the correct partner among 4 possible candidates in the last level.

## Related Designs
- [3D To 2D Protein Slice Puzzle Pattern](3d-to-2d-protein-slice-puzzle-pattern.md)

## Examples
-

## Key Sources
- Frederic Fol Leymarie, William Latham, Guido Salimbeni, Suhail A. Islam, Christopher Reynolds, Charlie Cook, Luis Armas Suarez, Richard Leinfellner, and Michael J. E. Sternberg. (2022). Bioblox 2.5D — Developing an Educational Game Based on Protein Docking. https://arxiv.org/abs/2204.12425
