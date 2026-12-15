---
type: design
id: reciprocal-lattice-peak-position-tool-teaching
title: The reciprocal lattice as an intuitive tool for locating diffraction maxima, from tilted gratings toward X-ray diffraction on 3D crystals
description: "The article introduces the reciprocal lattice as \"the most useful tool for understanding the peak positions\" of diffraction gratings."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: ya-b-bazaliy-2025
    resource: "https://arxiv.org/abs/2508.07526"
    title: "Ya. B. Bazaliy. (2025). Numeric simulations build a bridge from a two-slit experiment to the basics of X-ray diffraction and coherent optics. https://arxiv.org/abs/2508.07526"
    author: Ya. B. Bazaliy
---

# The reciprocal lattice as an intuitive tool for locating diffraction maxima, from tilted gratings toward X-ray diffraction on 3D crystals

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article introduces the reciprocal lattice as "the most useful tool for understanding the peak positions" of diffraction gratings. Using a vector derivation of the phase difference k∆l = −q·δR valid in general 3D configurations, the peak condition becomes kout,parallel = kin,parallel + 2πm/d, visualized by reciprocal-lattice points G0m = 2πm/d on the grating line and outgoing wave vectors ending where perpendiculars cross a circle of radius k (Fig. 11). The 1D construction is presented as a stepping stone to 2D and 3D reciprocal lattices and the Ewald sphere construction for X-ray diffraction on crystals.

## Design Implications

### Context
#### Requirements
- Requires students to have met the grating-factor peak condition and the vector formula for the phase difference; the article notes a rigorous discussion of the delta-function limit is beyond introductory calculus, so numeric plots supply the empirical evidence
#### Constraints
- The relation between vectors G1,2 and d1,2 for 2D gratings is left undiscussed
- Crystal diffraction parallels the grating mathematics only in the limit of weak scattering, where X-rays operate

### Target Learners
- introductory physics students in a teaching-lab context

### Learning Goals
- understanding positions of diffraction maxima
- connecting grating demonstrations to X-ray diffraction and coherent optics

### Claims
- Grating Factor Form Factor Factorization Explains Peaks [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prerequisites** (Activate prior knowledge): no wiki element named. Students arrive having already met the grating-factor peak condition and the vector phase-difference formula.
2. **Vector derivation** (Present the general derivation): no wiki element named. Learners study a vector derivation of the phase difference valid in general 3D configurations, yielding the peak condition.
3. **Reciprocal-lattice visualization** (Visualize the peak condition): [Visual Imagery](../elements/visual-imagery.md). The peak condition is pictured as reciprocal-lattice points on the grating line with outgoing wave vectors ending on a circle of radius k.
4. **Numeric plots** (Supply empirical evidence): [Data Analysis](../elements/data-analysis.md). Since the delta-function limit is beyond introductory calculus, learners rely on numeric plots as the empirical evidence for the peaks.
5. **Toward 2D, 3D, and X-ray diffraction** (Extend and transfer): no wiki element named. The 1D construction serves as a stepping stone to 2D and 3D reciprocal lattices and the Ewald sphere construction for crystals.

## Related Designs
- 

## Examples
-

## Key Sources
- Ya. B. Bazaliy. (2025). Numeric simulations build a bridge from a two-slit experiment to the basics of X-ray diffraction and coherent optics. https://arxiv.org/abs/2508.07526
