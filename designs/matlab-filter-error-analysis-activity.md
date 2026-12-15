---
type: design
id: matlab-filter-error-analysis-activity
title: MATLAB filter error-analysis and optimization activity
description: "A MATLAB-based filter implementation activity set after the Fourier-transform sequence: students are told a previous designer filtered a signal to remove noise 'but has not achieved it in an optimal way', and must rep..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: eng-fernanda-zapata-bascuñán-2021
    resource: "https://www.google.com/search?q=%22Developing+signal+processing+skills%22+%22teaching+of+filters%22"
    title: "Eng. Fernanda Zapata Bascuñán, Msc. Eng. Marcelo Aráoz, Eng. Daniel Colón (2021). Developing signal processing skills: A proposal for the teaching of filters. https://www.google.com/search?q=%22Developing+signal+processing+skills%22+%22teaching+of+filters%22"
    author: Eng. Fernanda Zapata Bascuñán, Msc. Eng. Marcelo Aráoz, Eng. Daniel Colón
---

# MATLAB filter error-analysis and optimization activity

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A MATLAB-based filter implementation activity set after the Fourier-transform sequence: students are told a previous designer filtered a signal to remove noise 'but has not achieved it in an optimal way', and must report the prior designer's analysis, the error made, and the criteria for the optimal solution, 'limited to one and a half hours to solve the problem'.

## Design Implications

### Context
#### Requirements
- Students enter with solid knowledge of spectral analysis via the Fourier transform; MATLAB tools such as sptool or filter design are available.
#### Constraints
- The article identifies the absence of a meaningful title and the limited time-frame as design limitations that may have hindered comprehension and constrained synthesis and evaluation; it later refers to a nearly two-hour allocation despite stating a one-and-a-half-hour limit.

### Target Learners
- university engineering students in signal processing

### Learning Goals
- filter implementation, spectral analysis, error diagnosis and justification of design criteria

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scenario briefing** (Present problem): [Problem Presentation](../elements/problem-presentation.md). Students are told a previous designer filtered a signal to remove noise but did so sub-optimally.
2. **Diagnose the prior design** (Find the error): [Erroneous Examples](../elements/erroneous-examples.md). Students analyze the prior designer's flawed filter work and report the error made.
3. **Justify optimal criteria** (Argue criteria): no wiki element named. Students state and defend the criteria for an optimal filtering solution.
4. **Timed solution** (Perform under constraint): no wiki element named. Students solve and report the filter error-analysis within a strict time limit.

## Related Designs
- 

## Examples
-

## Key Sources
- Eng. Fernanda Zapata Bascuñán, Msc. Eng. Marcelo Aráoz, Eng. Daniel Colón (2021). Developing signal processing skills: A proposal for the teaching of filters. https://www.google.com/search?q=%22Developing+signal+processing+skills%22+%22teaching+of+filters%22
