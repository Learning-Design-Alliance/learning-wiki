---
type: design
id: monte-carlo-area-ratio-principle
title: "Monte Carlo area-ratio principle: randomly allocated points distribute in proportion to area"
description: "The article's core explanatory idea is that random sampling reflects area: \"the ratio of the areas of a circle and a square is equal to the ratio of the number of points N0 (that fall into a circle) and the total numb..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: oleg-yavoruk-2018
    resource: "https://eric.ed.gov"
    title: "Oleg Yavoruk. (2018). How does the Monte Carlo method work?. https://eric.ed.gov"
    author: Oleg Yavoruk
---

# Monte Carlo area-ratio principle: randomly allocated points distribute in proportion to area

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's core explanatory idea is that random sampling reflects area: "the ratio of the areas of a circle and a square is equal to the ratio of the number of points N0 (that fall into a circle) and the total number of points N1". The author expresses this as "The larger the area, the more points it gets." Tearing a painted blank is presented as a manual algorithm for generating these random points, letting students see the mechanism without computers.

## Design Implications

### Context
#### Requirements
- A bounding figure (square) with known area containing the target figure (circle), and a method of randomly allocating points within it
#### Constraints
- Accuracy improves only with a large number of tests, per the article's own reasoning

### Target Learners
- school and university physics students

### Learning Goals
- understanding the mechanism of the Monte Carlo method
- numerical estimation of Pi and areas

### Claims
- 

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): having students physically enact the probabilistic Monte Carlo sampling by tearing a painted blank to generate random points, then tabulating counts inside vs. outside the circle and comparing the point ratio to the area ratio to estimate Pi

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set up the figures** (prepare): no wiki element named. Start from a bounding square of known area containing the target circle.
2. **Tear the painted blank** (enact): [Act It Out](../elements/act-it-out.md). Tear a painted blank to generate random points across the square.
3. **Tabulate the counts** (record): [Data Analysis](../elements/data-analysis.md). Tabulate the counts of points inside vs. outside the circle.
4. **Compare ratios to estimate Pi** (estimate): [Data Analysis](../elements/data-analysis.md). Compare the point ratio to the area ratio to estimate Pi.

## Related Designs
- 

## Examples
-

## Key Sources
- Oleg Yavoruk. (2018). How does the Monte Carlo method work?. https://eric.ed.gov
