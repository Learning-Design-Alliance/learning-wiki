---
type: design
id: marble-game-kmc-conceptual-framework
title: "The Marble Game: a prototypical kinetic Monte Carlo framework for stochastic processes across the STEM disciplines"
description: The marble game is a two-box stochastic model in which marbles jump between boxes with rate constant k due to random thermal motion, simulated with a ten-sided die and implemented by students in Excel.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: peter-hugo-nelson-2012
    resource: "http://circle4.com/biophysics"
    title: "Peter Hugo Nelson. (2012). Teaching introductory STEM with the Marble Game. http://circle4.com/biophysics"
    author: Peter Hugo Nelson
---

# The Marble Game: a prototypical kinetic Monte Carlo framework for stochastic processes across the STEM disciplines

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The marble game is a two-box stochastic model in which marbles jump between boxes with rate constant k due to random thermal motion, simulated with a ten-sided die and implemented by students in Excel. The article describes it as "a prototypical kinetic Monte Carlo (kMC) method that can be used to solve the master equations for stochastic processes (Markov chains)", isomorphic with a reversible first-order chemical reaction, and applicable to diffusion, osmosis, ion permeation and other molecular-level processes across STEM.

## Design Implications

### Context
#### Requirements
- A ten-sided die, ten marbles and two boxes for the physical class activity, and a blank Excel spreadsheet in which students write and implement their own algorithms
#### Constraints
- The introductory sequence of Modules 1-3 is required before the approach can be applied to other STEM areas, taking about 3 weeks of a 3-4 credit-hour course

### Target Learners
- undergraduate life science majors
- introductory STEM students

### Learning Goals
- quantitative scientific modeling
- stochastic (kinetic Monte Carlo) simulation of molecular-level processes
- algorithmic thinking and finite difference methods

### Claims
- [Osmosis Final Exam Transfer Marble Game](../claims/osmosis-final-exam-transfer-marble-game.md) [+M]

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): students play a physical two-box marble game whose die-rolled jumps are isomorphic to stochastic molecular processes (reversible first-order reaction, diffusion, osmosis), then tabulate the marble counts and compare them against the kinetic model, including re-implementing the same rules in Excel

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Physical marble game** (concretize): [Concrete Modeling](../elements/concrete-modeling.md). Roll a ten-sided die so marbles jump between two boxes with rate constant k.
2. **Excel implementation** (formalize): [Simulation](../elements/simulation.md). Write and implement their own algorithms for the stochastic model in a blank Excel spreadsheet.
3. **Apply across STEM** (transfer): no wiki element named. Apply the kMC approach to other molecular-level processes such as diffusion, osmosis and ion permeation.

## Related Designs
- 

## Examples
-

## Key Sources
- Peter Hugo Nelson. (2012). Teaching introductory STEM with the Marble Game. http://circle4.com/biophysics
