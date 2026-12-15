---
type: design
id: multi-test-subdivided-blank-pattern
title: "Multi-test blank pattern: one drawn sheet subdivided to yield several independent Monte Carlo tests"
description: "The article's materials are organized so a single drawn blank supports repeated tests: dividing the circle-square drawing \"into four parts (quadrants)\" gives four tests, and \"The Appendix 1 (at the end of the paper) p..."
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

# Multi-test blank pattern: one drawn sheet subdivided to yield several independent Monte Carlo tests

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's materials are organized so a single drawn blank supports repeated tests: dividing the circle-square drawing "into four parts (quadrants)" gives four tests, and "The Appendix 1 (at the end of the paper) presents the blank with five tests." Each tear-up is one trial; results are tabulated (k, N1, N0), averaged, and an uncertainty computed with Student's t-factor. This lesson-level design pattern makes replication and error analysis practical in class.

## Design Implications

### Context
#### Requirements
- A reproducible printed blank with a fixed number of test regions
- a results table for averaging and uncertainty calculation
#### Constraints
- The printed demonstration used kmax = 4 tests with tp,N = 2.35 at p = 90%

### Target Learners
- school and university physics students

### Learning Goals
- measurement uncertainty estimation
- experimental comparison with a known theoretical value

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Printed blank** (setup): no wiki element named. Use a reproducible printed circle-square sheet subdivided into a fixed number of test regions.
2. **Tear-up trial** (test): [Experimentation](../elements/experimentation.md). Tear up the blank once, each tear-up counting as one independent Monte Carlo trial.
3. **Tabulate results** (record): [Data Analysis](../elements/data-analysis.md). Record each trial's counts in a results table as (k, N1, N0).
4. **Average and compute uncertainty** (analyze): [Data Analysis](../elements/data-analysis.md). Average the tabulated trials and compute an uncertainty using Student's t-factor.
5. **Compare with theory** (evaluate): no wiki element named. Compare the experimental result against a known theoretical value.

## Principles Applied
- [Error Analysis](../principles/error-analysis.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Oleg Yavoruk. (2018). How does the Monte Carlo method work?. https://eric.ed.gov
