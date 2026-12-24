---
type: design
id: simulation-plus-optical-demonstration-pattern
title: Lecture demonstration combining simulation and hands-on optical experiments for teaching signal-processing mathematics
description: "The paper's teaching pattern pairs numerical simulations with physical optical demonstration experiments so students can see abstract operations concretely."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: debesh-choudhury-2018
    resource: "https://arxiv.org/abs/1810.08533"
    title: "Debesh Choudhury. (2018). Teaching the concept of convolution and correlation using Fourier transform. https://arxiv.org/abs/1810.08533"
    author: Debesh Choudhury
---

# Lecture demonstration combining simulation and hands-on optical experiments for teaching signal-processing mathematics

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 12 studies (7 causal, 2 quant-synthesis, 2 review, 1 design), `q1`–`q4` · 5 of 12 report an effect size · 1 claim rests on one study

## Description
The paper's teaching pattern pairs numerical simulations with physical optical demonstration experiments so students can see abstract operations concretely. Optical implementations include a Mach-Zehnder interferometric arrangement for amplitude addition, a converging-lens setup demonstrating the convolution theorem, a 4f setup for the Abbe-Porter experiment and spatial filtering, and joint-transform correlation recording and replay setups. The author reports that "This method of teaching using simulation and hands-on experiments can stimulate the curiosity of the students" and that student feedback "has been quite encouraging".

## Design Implications

### Context
#### Requirements
- Optical components: collimated laser beam, grating transparencies, beam-splitters, converging FT lenses, and a photographic plate or digital camera for recording joint Fourier transforms
#### Constraints
- The optical demonstrations require coherent optics laboratory equipment, which the paper describes in its setups but does not claim is available in all teaching contexts

### Target Learners
- undergraduate electrical, electronics and communication engineering students

### Learning Goals
- understanding convolution and correlation
- understanding spatial filtering and the convolution theorem

### Claims

- [2D Spatial Signals Clearer For Convolution Teaching](../claims/2d-spatial-signals-clearer-for-convolution-teaching.md) [+W]
- [A systematic review argues that concrete materials aid mathematics and science learning when they are explicitly and gradually connected to the abstract symbols they represent](../claims/manipulatives-require-connection-to-concept.md) [+W]
- [Adding a second kind of representation can improve learning, but the benefit depends on conditions such as whether learners can read the representations](../claims/multiple-representations-improve-learning.md) [+M]
- [Brief physical experience improves physics quiz scores in one set of experiments, while physical and virtual experimentation teach heat and temperature concepts equally well in another](../claims/physical-experience-enhances-science-learning.md) [+M]
- [Manipulatives Improve Math Learning](../claims/manipulatives-improve-math-learning.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Numerical simulation** (visualize): [Simulation](../elements/simulation.md). See the abstract signal-processing operation computed in a numerical simulation.
2. **Hands-on optical experiment** (concretize): [Hands-on Learning](../elements/hands-on-learning.md). Meet the same operation performed with real optical components, from the Mach-Zehnder interferometer to the 4f spatial-filtering setup.

## Related Designs

- [Correlation as convolution with the functionally inverted signal, explained via the Fourier transform](correlation-as-inverted-convolution-fourier-framework.md)

## Examples
-

## Key Sources
- Debesh Choudhury. (2018). Teaching the concept of convolution and correlation using Fourier transform. https://arxiv.org/abs/1810.08533
