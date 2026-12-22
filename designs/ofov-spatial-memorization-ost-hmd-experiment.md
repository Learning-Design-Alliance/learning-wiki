---
type: design
id: ofov-spatial-memorization-ost-hmd-experiment
title: OST-HMD spatial memorization experiment with simulated overlay field of view conditions
description: "An experimental setup in which an optical see-through head-mounted display is \"simulated on an immersive HMD\" so that the overlay field of view of the augmentable area can be varied."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: nicko-r-caluya-2021
    resource: "https://doi.org/10.1016/j.cag.2021.09.004"
    title: "Nicko R Caluya, Alexander Plopski, Christian Sandor, Yuichiro Fujimoto, Masayuki Kanbara, Hirokazu Kato. (2021). Does overlay field of view in head-mounted displays affect spatial memorization?. Computers and Graphics. https://doi.org/10.1016/j.cag.2021.09.004"
    author: Nicko R Caluya, Alexander Plopski, Christian Sandor, Yuichiro Fujimoto, Masayuki Kanbara, Hirokazu Kato
---

# OST-HMD spatial memorization experiment with simulated overlay field of view conditions

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
An experimental setup in which an optical see-through head-mounted display is "simulated on an immersive HMD" so that the overlay field of view of the augmentable area can be varied. Eighteen participants performed a spatial memorization task in "a simulation of a work environment" across three phases with OFOV sizes of 30, 70, and 110 degrees diagonal, followed by recall tests including a real-world transfer test two days later. It serves as a reusable paradigm for isolating OFOV effects on spatial memory.

## Design Implications

### Context
#### Requirements
- An immersive HMD capable of simulating an OST-HMD with a controlled overlay field of view of the augmentable area
#### Constraints
- The OST-HMD was simulated on an immersive HMD rather than using a physical optical see-through device

### Target Learners
- adult users of augmented reality work-environment training

### Learning Goals
- memorization of spatial locations of objects

### Claims
- [Small Ofov No Short Term Recall Effect](../claims/small-ofov-no-short-term-recall-effect.md) [+M]
- [Small Ofov No Transfer Effect Two Days](../claims/small-ofov-no-transfer-effect-two-days.md) [+M]
- [Head Rotation Less With 110 Degree Ofov](../claims/head-rotation-less-with-110-degree-ofov.md) [+M]
- [Object Proximity Interacts With Small Ofov](../claims/object-proximity-interacts-with-small-ofov.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **30-degree OFOV memorization** (memorize): no wiki element named. Perform the spatial memorization task in the simulated work environment with the overlay field of view of the augmentable area set to 30 degrees diagonal.
2. **70-degree OFOV memorization** (memorize): no wiki element named. Repeat the spatial memorization task with the overlay field of view widened to 70 degrees diagonal.
3. **110-degree OFOV memorization** (memorize): no wiki element named. Complete the memorization task a third time under the largest 110-degree overlay field of view.
4. **Recall tests** (assess recall): [Assess performance](../elements/assess-performance.md). Take recall tests on the memorized spatial locations.
5. **Real-world transfer test** (assess transfer): [Assess performance](../elements/assess-performance.md). Return two days later to recall the memorized locations in a real-world transfer test.

## Related Designs
- 

## Examples
-

## Key Sources
- Nicko R Caluya, Alexander Plopski, Christian Sandor, Yuichiro Fujimoto, Masayuki Kanbara, Hirokazu Kato. (2021). Does overlay field of view in head-mounted displays affect spatial memorization?. Computers and Graphics. https://doi.org/10.1016/j.cag.2021.09.004
