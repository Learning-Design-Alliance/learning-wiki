---
type: design
id: arduino-thermometer-and-light-absorption-experiments
title: "Two Arduino-built classroom experiments: the termômetro (thermology) and absorção luminosa (optics)"
description: The research produced two classroom experiments.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: lima-2020
    resource: "https://arxiv.org/abs/2003.10594"
    title: "Lima, Ítalo M. de, Souza, Emanuel V. de, & Araújo, Francisco D. V. de. (2020). O uso do Arduíno como uma ferramenta metodológica para o ensino de física no ensino médio. https://arxiv.org/abs/2003.10594"
    author: "Lima, Ítalo M. de, Souza, Emanuel V. de, & Araújo, Francisco D. V. de"
---

# Two Arduino-built classroom experiments: the termômetro (thermology) and absorção luminosa (optics)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The research produced two classroom experiments. The termômetro was built "com o objetivo de captar a temperatura, pressão atmosférica e altitude", supporting initial concepts of "temperatura, energia térmica, calor e as transformações gasosas". The absorção luminosa experiment aims to "discutir os conceitos sobre absorção da luz em diferentes cores", using two BPM 180 sensors attached to the outside of two metal hemispheres with different internal colors under an incandescent lamp. Both use the Arduino UNO Rev. 3 with LCD, potenciômetros, jumpers and a protoboard, and were applied with written activity scripts (Apêndices A and B).

## Design Implications

### Context
#### Requirements
- Arduino UNO Rev. 3, one (termologia) or two (óptica) BMP 180 sensors, potenciômetros, an LCD, jumpers, a protoboard and a power source or USB cable; the óptica experiment additionally requires two metal hemispheres with different internal colors and an incandescent lamp.
#### Constraints
- The article does not present the experiments' source code, stating that "o objetivo da pesquisa não é fornecer um tutorial"; readers wanting code details may contact the authors.

### Target Learners
- second-year high-school students

### Learning Goals
- concepts of temperature, heat, thermal equilibrium and thermometric scales
- light absorption, reflection and transmission in different colors

### Claims
- [86 Percent Experiment Contributed Significantly Learning](../claims/86-percent-experiment-contributed-significantly-learning.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Run the Arduino experiment** (explore): [Experimentation](../elements/experimentation.md). Use the sensor-built apparatus to capture measurements of temperature, pressure, altitude, or light absorption.
2. **Discuss the concepts** (discuss): [Class Discussion](../elements/class-discussion.md). Talk through the physics concepts the experiment is meant to surface, such as light absorption in different colors.
3. **Complete the activity script** (practice): no wiki element named. Work through the written activity script that accompanied the experiment.

## Related Designs
- 

## Examples
-

## Key Sources
- Lima, Ítalo M. de, Souza, Emanuel V. de, & Araújo, Francisco D. V. de. (2020). O uso do Arduíno como uma ferramenta metodológica para o ensino de física no ensino médio. https://arxiv.org/abs/2003.10594
