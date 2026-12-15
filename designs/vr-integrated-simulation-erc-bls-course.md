---
type: design
id: vr-integrated-simulation-erc-bls-course
title: VR-integrated simulations within a standard ERC BLS–AED course
description: "A course design that embeds VR simulations inside a standard ERC BLS–AED course rather than replacing it: \"The two groups received the same training, with the only difference being that the integrated simulations were..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: jordi-castillo-2023
    resource: "https://doi.org/10.3390/ijerph20054095"
    title: "Jordi Castillo, Encarna Rodríguez-Higueras, Ricardo Belmonte, Carmen Rodríguez, Alejandro López and Alberto Gallart (2023). Efficacy of Virtual Reality Simulation in Teaching Basic Life Support and Its Retention at 6 Months. Int. J. Environ. Res. Public Health 20(5), 4095. https://doi.org/10.3390/ijerph20054095"
    author: Jordi Castillo, Encarna Rodríguez-Higueras, Ricardo Belmonte, Carmen Rodríguez, Alejandro López and Alberto Gallart
---

# VR-integrated simulations within a standard ERC BLS–AED course

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A course design that embeds VR simulations inside a standard ERC BLS–AED course rather than replacing it: "The two groups received the same training, with the only difference being that the integrated simulations were performed in the virtual group with the help of VR." Each individual case lasts 15 minutes and the simulation ends with a structured debriefing, while classmates observe the VR performance on a big screen or practice on their own mannequins.

## Design Implications

### Context
#### Requirements
- VR equipment plus an instructor explanation of the platform before the simulations
- A structured debriefing at the end of each simulation
#### Constraints
- Adaptation to the glasses was not well tolerated by all students

### Target Learners
- first-year university health sciences students

### Learning Goals
- BLS–AED competencies measured after training and at six months

### Claims
- [Bls Vr Similar Knowledge Mannequin Skills Post Course](../claims/bls-vr-similar-knowledge-mannequin-skills-post-course.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring each embedded VR case as a 15-minute simulation preceded by instructor explanation of the platform and closed with a structured debriefing, while classmates observe or practice in parallel

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Platform orientation** (orient): no wiki element named. The instructor explains the VR platform before the simulations begin.
2. **VR simulation case** (simulate): [Simulation](../elements/simulation.md). Perform each 15-minute BLS–AED case inside the VR simulation.
3. **Peer observation and mannequin practice** (observe, practice): [Practice](../elements/practice.md). While a classmate's case runs, watch the VR performance on the big screen or practice on your own mannequin.
4. **Structured debriefing** (reflect): [Debrief](../elements/debrief.md). Close each simulation with a structured debriefing.
5. **Competency assessment** (assess): [Assess performance](../elements/assess-performance.md). Measure BLS–AED competencies after training and again at six months.

## Related Designs
- 

## Examples
-

## Key Sources
- Jordi Castillo, Encarna Rodríguez-Higueras, Ricardo Belmonte, Carmen Rodríguez, Alejandro López and Alberto Gallart (2023). Efficacy of Virtual Reality Simulation in Teaching Basic Life Support and Its Retention at 6 Months. Int. J. Environ. Res. Public Health 20(5), 4095. https://doi.org/10.3390/ijerph20054095
