---
type: design
id: discretized-space-time-recurrence-framework
title: Discretized space-time recurrence framework for classical, stochastic and quantum evolution
description: "The article's organizing framework formulates classical, stochastic and quantum evolution in a discretized space-time, where 'the evolution equations become recurrence relations that students are ﬁrst required to hand..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: emilio-balzano-2017
    resource: "https://arxiv.org/abs/1705.11141"
    title: "Emilio Balzano, Eliana D'Ambrosio, Rodofo Figari. (2017). An algorithm-based introduction to the evolution of physical systems. https://arxiv.org/abs/1705.11141"
    author: "Emilio Balzano, Eliana D'Ambrosio, Rodofo Figari"
---

# Discretized space-time recurrence framework for classical, stochastic and quantum evolution

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's organizing framework formulates classical, stochastic and quantum evolution in a discretized space-time, where 'the evolution equations become recurrence relations that students are ﬁrst required to handle with the use of a spreadsheet'. Given any initial condition, solutions at any future time are computed and graphically represented, and the continuous limit is obtained qualitatively at scales where discretization becomes unnoticeable. The same scheme supports the paper's unified comparison of the three dynamical regimes.

## Design Implications

### Context
#### Requirements
- Students handle the recurrence relations with a spreadsheet; for the stochastic section, previous knowledge of some basic elements of probability theory such as joint and conditional probability and Bayes' theorem
#### Constraints
- The article states a rigorous theory is missing while the value of the time step remains unspecified
- The project uses the simplest form of discretization of differential equations, without entering any stability problem of the numerical computation

### Target Learners
- high school students
- second-year physics and mathematics students in the Didactics of Physics course
- high school science teachers

### Learning Goals
- evolution equations of classical, stochastic and quantum systems
- the distinctive role played by probability in different contexts

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Graphical representation** (represent): [Creating Visual Representations](../elements/creating-visual-representations.md). Solutions at any future time are computed from any initial condition and represented graphically.
2. **Continuous limit** (interpret): no wiki element named. The continuous limit is obtained qualitatively at scales where discretization becomes unnoticeable.
3. **Regime comparison** (compare): [Comparing Cases](../elements/comparing-cases.md). The same scheme is used to compare the classical, stochastic and quantum dynamical regimes.

## Related Designs

- [Spreadsheet as a recursive-algorithm environment for numerical solutions of evolution equations](spreadsheet-recursive-evolution-equations.md)

## Examples
-

## Key Sources
- Emilio Balzano, Eliana D'Ambrosio, Rodofo Figari. (2017). An algorithm-based introduction to the evolution of physical systems. https://arxiv.org/abs/1705.11141
