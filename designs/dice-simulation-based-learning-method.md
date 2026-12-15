---
type: design
id: dice-simulation-based-learning-method
title: "DICE: a problem- and simulation-based learning method combining design, interpretation, computation, and estimation of a scientific investigation"
description: DICE is an engaging learning method that enables students to use simple simulations to design, analyze, and interpret a realistic epidemiological study.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: de-azevedo-cardoso-taiane-2024
    resource: "https://doi.org/10.2196/52679"
    title: "de Azevedo Cardoso Taiane, Waleed Muhammad, Ogut Eren, Marques da Cruz Manuel, Thiesmeier Robert, Orsini Nicola. (2024). Rolling the DICE (Design, Interpret, Compute, Estimate): Interactive Learning of Biostatistics With Simulations. JMIR Medical Education. https://doi.org/10.2196/52679"
    author: de Azevedo Cardoso Taiane, Waleed Muhammad, Ogut Eren, Marques da Cruz Manuel, Thiesmeier Robert, Orsini Nicola
---

# DICE: a problem- and simulation-based learning method combining design, interpretation, computation, and estimation of a scientific investigation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
DICE is an engaging learning method that enables students to use simple simulations to design, analyze, and interpret a realistic epidemiological study. The acronym represents the learning steps involved, but not in order, and the method combines problem-oriented learning with Monte Carlo simulations. The overall aim is to promote statistical reasoning in the health sciences by combining medical and statistical knowledge in designing epidemiological studies. The article states that "The use of DICE as a learning tool combines problem-oriented learning [10,11] with simulations [12]."

## Design Implications

### Context
#### Requirements
- Students work in small groups to plan, generate, analyze, interpret, and communicate their own scientific investigation with simulations
- Access to statistical software such as Stata or R to generate and analyze simulated data
#### Constraints
- The effectiveness of DICE in conveying statistical concepts in epidemiology has not been formally evaluated yet
- The proposed simulation method is practically limited to only a few numbers of parameters, as each additional variable increases the complexity of the DGM exponentially

### Target Learners
- Graduate students in medical sciences, including public health and epidemiology

### Learning Goals
- Fundamental statistical concepts such as sampling variability, error probabilities, and the construction of statistical models
- Combining substantive medical knowledge and statistical concepts

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Plan the investigation** (frame problem): [Problem Scenario](../elements/problem-scenario.md). Work in small groups to plan their own scientific investigation of a realistic epidemiological question.
2. **Design the study** (structure inquiry): no wiki element named. Design a realistic epidemiological study combining medical and statistical knowledge.
3. **Generate simulated data** (simulate): [Simulation](../elements/simulation.md). Generate their own simulated data using Monte Carlo simulations in statistical software.
4. **Analyze the data** (compute): [Data Analysis](../elements/data-analysis.md). Analyze the simulated data with statistical software such as Stata or R.
5. **Interpret and communicate** (interpret findings): no wiki element named. Interpret the results and communicate their investigation, building statistical reasoning.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- de Azevedo Cardoso Taiane, Waleed Muhammad, Ogut Eren, Marques da Cruz Manuel, Thiesmeier Robert, Orsini Nicola. (2024). Rolling the DICE (Design, Interpret, Compute, Estimate): Interactive Learning of Biostatistics With Simulations. JMIR Medical Education. https://doi.org/10.2196/52679
