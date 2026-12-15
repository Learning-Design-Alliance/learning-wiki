---
type: design
id: cycloid-brachistochrone-lab-apparatus
title: "Cycloid brachistochrone laboratory apparatus: grooved flexible track, billiard ball, digital timer with fork-type light barriers, string and ruler"
description: "A low-cost apparatus for the introductory mechanics laboratory consisting of \"a thin, grooved track made of a long flexible metal bar (or hard plastic) fixed by clamps\", a small billiard ball, a digital timer connecte..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: r-akoglu-2017
    resource: "https://arxiv.org/abs/1702.06597"
    title: "R. Akoglu, S. Habib Mazharimousavi, and M. Halilsoy. (2017). Cycloid Experiment for freshmen physics labs. https://arxiv.org/abs/1702.06597"
    author: R. Akoglu, S. Habib Mazharimousavi, and M. Halilsoy
---

# Cycloid brachistochrone laboratory apparatus: grooved flexible track, billiard ball, digital timer with fork-type light barriers, string and ruler

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A low-cost apparatus for the introductory mechanics laboratory consisting of "a thin, grooved track made of a long flexible metal bar (or hard plastic) fixed by clamps", a small billiard ball, a digital timer connected to a fork-type light barrier, and string and ruler to measure arclengths. The track is fixed at point A by a screw while the other end through fixed point O is variable, letting students reshape the path between descents; light barriers at O and A trigger the timer electronically. Students record descent times and path lengths for eight paths to identify the minimum-time curve.

## Design Implications

### Context
#### Requirements
- The track must be at least 2 meters long both for a good demonstration and to detect significant time differences
- The starting point O at which the timer is triggered electronically must remain fixed across all paths
- An extra piece of track at A is necessary to provide proper flattening at the minimum of the inverted half cycloid
#### Constraints
- The experiment uses only half of the cycloid, 0 ≤ φ ≤ π; the authors note a longer track could cover the second half but symmetry makes this unnecessary

### Target Learners
- freshman physics students
- sophomore physics students
- non-physics major students in introductory mechanics

### Learning Goals
- understanding the brachistochrone (minimum time of descent under gravity)
- energy conservation relating speed and vertical position
- experimental error analysis comparing measured and theoretical arclengths

### Claims
- [Cycloid P4 Minimum Descent Time Verified](../claims/cycloid-p4-minimum-descent-time-verified.md) [+M]
- Cycloid Arclength Theory Experiment Under One Percent [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Reshape the track** (vary): [Experimentation](../elements/experimentation.md). Students reshape the flexible track between fixed points O and A to set up a new descent path.
2. **Time the descent** (measure): no wiki element named. Students release the ball down the shaped path while the light barriers trigger the timer.
3. **Record eight paths** (collect): no wiki element named. Students log descent times and path lengths for each of the eight track shapes.
4. **Identify the fastest curve** (analyze): [Data Analysis](../elements/data-analysis.md). Students compare times across the paths to find the minimum-time curve.
5. **Compare with theory** (validate): [Data Analysis](../elements/data-analysis.md). Students compare measured and theoretical arclengths to assess experimental error.

## Related Designs

- [Brachistochrone problem framing: among infinitely many paths between two fixed points, the minimum-time curve is a cycloid](brachistochrone-cycloid-minimum-time-framework.md)

## Examples
-

## Key Sources
- R. Akoglu, S. Habib Mazharimousavi, and M. Halilsoy. (2017). Cycloid Experiment for freshmen physics labs. https://arxiv.org/abs/1702.06597
