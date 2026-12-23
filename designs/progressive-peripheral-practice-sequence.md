---
type: design
id: progressive-peripheral-practice-sequence
title: Progressive ten-practice laboratory sequence mapping course topics onto platform peripherals
description: "The educational plan structured \"a progressive sequence of ten experimental practices, designed to address the main peripherals and functions of the STM32Lab gradually.\" Each exercise was \"intentionally planned to int..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: cepeda-argüelles-2026
    resource: "https://doi.org/10.3390/educsci16010157"
    title: "Cepeda-Argüelles, A.; García-Vázquez, F.; Miranda-Barreras, P. C.; Nava-Pintor, J. A.; Luque-Vega, L. F.; Vázquez-Reyes, S.; Martínez-Blanco, Ma. del R.; Ibarra-Pérez, T.; Guerrero-Osuna, H. A. (2026). Improving Learning Outcomes in Microcontroller Courses Using an Integrated STM32 Educational Laboratory: A Quasi-Experimental Study. Educ. Sci. 16(1), 157. https://doi.org/10.3390/educsci16010157"
    author: Cepeda-Argüelles, A.; García-Vázquez, F.; Miranda-Barreras, P. C.; Nava-Pintor, J. A.; Luque-Vega, L. F.; Vázquez-Reyes, S.; Martínez-Blanco, Ma. del R.; Ibarra-Pérez, T.; Guerrero-Osuna, H. A
---

# Progressive ten-practice laboratory sequence mapping course topics onto platform peripherals

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The educational plan structured "a progressive sequence of ten experimental practices, designed to address the main peripherals and functions of the STM32Lab gradually." Each exercise was "intentionally planned to integrate theoretical content and key competencies from the microcontroller course," so students advanced "from basic concepts of digital configuration and control to more complex embedded applications that incorporate multiple system modules." The sequence ran over five weeks with identical syllabus and assessment for both groups.

## Design Implications

### Context
#### Requirements
- A hardware platform whose modules map directly onto the course's topics and competencies
#### Constraints
- Implemented over five weeks corresponding to the C programming language module of the course

### Target Learners
- undergraduate engineering students in microcontroller courses

### Learning Goals
- gradual skill development in digital configuration, peripheral use, communication, and multi-module embedded applications

### Claims
- [Stm32Lab Sessions 27 Min Faster](../claims/stm32lab-sessions-27-min-faster.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Foundational practices** (establish foundations): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Start the ten-practice sequence with experimental practices on basic digital configuration and control.
2. **Theory-integrated exercises** (apply theory): [Practice](../elements/practice.md). Work through exercises that tie course theory and competencies to the platform's peripherals.
3. **Complex applications** (extend skills): [Graded Exposure](../elements/graded-exposure.md). Advance to demanding embedded applications that combine several system modules.
4. **Assessment** (measure mastery): [Assess performance](../elements/assess-performance.md). Complete the shared assessment at the end of the five-week sequence.

## Related Designs
- 

## Examples
-

## Key Sources
- Cepeda-Argüelles, A.; García-Vázquez, F.; Miranda-Barreras, P. C.; Nava-Pintor, J. A.; Luque-Vega, L. F.; Vázquez-Reyes, S.; Martínez-Blanco, Ma. del R.; Ibarra-Pérez, T.; Guerrero-Osuna, H. A. (2026). Improving Learning Outcomes in Microcontroller Courses Using an Integrated STM32 Educational Laboratory: A Quasi-Experimental Study. Educ. Sci. 16(1), 157. https://doi.org/10.3390/educsci16010157
