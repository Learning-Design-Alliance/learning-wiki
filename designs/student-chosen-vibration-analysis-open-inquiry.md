---
type: design
id: student-chosen-vibration-analysis-open-inquiry
title: "Open-inquiry lab task pattern: student-chosen everyday periodic signal analyzed with smartphone accelerometer and DFT"
description: "The task follows \"a skills-based approach to laboratory work, emphasizing the role of open inquiry and learning experimental skills such as experimental design and data analysis over cookbook-style closed instructions\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: p-pirinen-2023
    resource: "https://arxiv.org/abs/2306.08436"
    title: "P. Pirinen, P. Klein, S. Z. Lahme, A. Lehtinen, L. Rončević, and A. Susac. (2023). Learning digital signal processing using an interactive Jupyter notebook and smartphone accelerometer data. https://arxiv.org/abs/2306.08436"
    author: P. Pirinen, P. Klein, S. Z. Lahme, A. Lehtinen, L. Rončević, and A. Susac
---

# Open-inquiry lab task pattern: student-chosen everyday periodic signal analyzed with smartphone accelerometer and DFT

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The task follows "a skills-based approach to laboratory work, emphasizing the role of open inquiry and learning experimental skills such as experimental design and data analysis over cookbook-style closed instructions". Students pick a periodic signal at home or on campus (e.g. washing machine spin-dry, phone vibration alarm, own heart rate), design the measurement, collect accelerometer data via phyphox, and analyze it with a DFT in the notebook. The design and data collection are left open for students to decide.

## Design Implications

### Context
#### Requirements
- Access to a smartphone with an accelerometer and the phyphox app, and the Jupyter notebook with Python analysis tools
#### Constraints
- Example contexts are intentionally relatively simple so attention stays on the data-analysis method; the task suits distance-learning and on-campus settings

### Target Learners
- beyond-first-year university physics students

### Learning Goals
- experimental design
- data analysis
- digital signal processing

### Claims
- [Open Target Engagement And Data Window Pitfalls](../claims/open-target-engagement-and-data-window-pitfalls.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pick a signal** (choose focus): no wiki element named. Picks their own periodic signal at home or on campus to investigate.
2. **Design the measurement** (plan): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Designs the measurement themselves, with the design left open for students to decide.
3. **Collect accelerometer data** (measure): [Experimentation](../elements/experimentation.md). Collects accelerometer data from the chosen signal using phyphox.
4. **Analyze with DFT** (analyze): [Data Analysis](../elements/data-analysis.md). Analyzes the recorded signal with a DFT in the Jupyter notebook.

## Related Designs
- 

## Examples
-

## Key Sources
- P. Pirinen, P. Klein, S. Z. Lahme, A. Lehtinen, L. Rončević, and A. Susac. (2023). Learning digital signal processing using an interactive Jupyter notebook and smartphone accelerometer data. https://arxiv.org/abs/2306.08436
