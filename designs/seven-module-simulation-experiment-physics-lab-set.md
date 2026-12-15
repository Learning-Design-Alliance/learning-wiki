---
type: design
id: seven-module-simulation-experiment-physics-lab-set
title: A set of 7 laboratory modules combining computer simulations with experiments for calculus-based physics
description: "The article describes a complete set of laboratory classes for a 1-year calculus-based physics course, composed of \"7 modules designed to bring together experiments and computer simulations\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: sergey-v-samsonau-2018
    resource: "https://arxiv.org/abs/1804.09264"
    title: "Sergey V. Samsonau. (2018). Computer simulations combined with experiments for calculus-based physics laboratory course. arXiv preprint. https://arxiv.org/abs/1804.09264"
    author: Sergey V. Samsonau
---

# A set of 7 laboratory modules combining computer simulations with experiments for calculus-based physics

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article describes a complete set of laboratory classes for a 1-year calculus-based physics course, composed of "7 modules designed to bring together experiments and computer simulations". Topics include motion with drag, pendulum with arbitrary amplitude, the Magnus effect, centripetal force, a ball rolling on shaped tracks, Doppler shift with Fourier transformation, and equipotential lines. The set was taught for 2 years at Princeton International School of Mathematics and Science.

## Design Implications

### Context
#### Requirements
- Access to Wolfram Mathematica and a physics laboratory with equipment students can use and extend
#### Constraints
- Designed for a limited lab schedule of 40 minutes of class time once a week plus out-of-class work, 3 weeks per module
- Author notes the sequence "is not set in stone" and instructors should adjust it for their students

### Target Learners
- advanced high school students in AP physics
- college students in calculus-based physics

### Learning Goals
- performing computer simulations of physical phenomena
- designing and conducting experiments
- comparing simulation predictions with experimental data

### Claims

- [The author argues that combining simulations with experiments helps students see the connection between them and understand their limitations](../claims/simulation-experiment-combination-builds-connection-awareness.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Simulate** (Model the phenomenon): [Simulation](../elements/simulation.md). Perform computer simulations of the module's physical phenomenon in Wolfram Mathematica.
2. **Experiment** (Test in the lab): [Experimentation](../elements/experimentation.md). Design and conduct real laboratory experiments with equipment students can use and extend.
3. **Compare** (Connect the two): [Data Analysis](../elements/data-analysis.md). Compare simulation predictions against experimental data to see each approach's connection and limitations.

## Related Designs
- 

## Examples
-

## Key Sources
- Sergey V. Samsonau. (2018). Computer simulations combined with experiments for calculus-based physics laboratory course. arXiv preprint. https://arxiv.org/abs/1804.09264
