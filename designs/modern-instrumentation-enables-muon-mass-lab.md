---
type: design
id: modern-instrumentation-enables-muon-mass-lab
title: Modern instrumentation makes the 1964 spark-chamber muon-mass experiment feasible for instructional laboratories
description: A 1964 proposal to measure the muon mass from spark-chamber decay tracks was never adopted by instructional lab developers because it required too much specialized technical expertise and photographic-film capture was...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: benjamin-brau-2009
    resource: "https://arxiv.org/abs/0907.5461"
    title: "Benjamin Brau, Christopher May, Robert Ormond, and John Essick. (2009). Determining the Muon Mass in an Instructional Laboratory. https://arxiv.org/abs/0907.5461"
    author: Benjamin Brau, Christopher May, Robert Ormond, and John Essick
---

# Modern instrumentation makes the 1964 spark-chamber muon-mass experiment feasible for instructional laboratories

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A 1964 proposal to measure the muon mass from spark-chamber decay tracks was never adopted by instructional lab developers because it required too much specialized technical expertise and photographic-film capture was too cumbersome. The article shows the experiment "can be implemented today with relative ease through the use of modern instrumentation, including CCD-based image acquisition", paired with an easy-to-replicate software simulation for extracting the muon mass from the data.

## Design Implications

### Context
#### Requirements
- CCD-based image acquisition to replace photographic-film capture of spark tracks
- Computer-controlled data acquisition so the experiment can run unattended overnight
#### Constraints
- The 1964 prototype was too cumbersome and required too much specialized technical expertise for most educators to copy

### Target Learners
- undergraduate physics students in an instructional laboratory

### Learning Goals
- experimental methods of elementary particle physics
- determination of a fundamental particle property from first-hand data

### Claims

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Capture spark tracks** (acquire data): [Experimentation](../elements/experimentation.md). Run the spark-chamber muon decay experiment with CCD-based image acquisition replacing photographic film.
2. **Extract the muon mass** (analyze data): [Data Analysis](../elements/data-analysis.md). Use the software simulation to extract the muon mass from the first-hand track data.

## Related Designs
- 

## Examples
-

## Key Sources
- Benjamin Brau, Christopher May, Robert Ormond, and John Essick. (2009). Determining the Muon Mass in an Instructional Laboratory. https://arxiv.org/abs/0907.5461
