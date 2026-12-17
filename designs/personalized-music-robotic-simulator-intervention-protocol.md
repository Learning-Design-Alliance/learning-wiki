---
type: design
id: personalized-music-robotic-simulator-intervention-protocol
title: Personalized music intervention protocol for robotic simulator training with detailed repertoire characterization
description: "A feasible protocol in which robotic-naive general surgery residents train on the RobotiX Mentor across three exercises (Pick and Place, Ring and Rail 1, Energy Dissection 1) in three runs: without music, with self-se..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: dias-guilherme-corvello-2026
    resource: "https://doi.org/10.1007/s11701-026-04100-2"
    title: "Dias Guilherme Corvello, Guiu Ramon Jorge, Silva Pedro Henrique Alves, de Andrade Heitor Zancheta, Strasser Rodrigo Tavore, da Silva Costa Carlos Dario, Filho Marco Antônio Ribeiro, Silva Gabriela Gouvea (2026). The influence of music on technical skill in robotic surgery among general surgery residents: a simulation-based experimental study. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-026-04100-2"
    author: Dias Guilherme Corvello, Guiu Ramon Jorge, Silva Pedro Henrique Alves, de Andrade Heitor Zancheta, Strasser Rodrigo Tavore, da Silva Costa Carlos Dario, Filho Marco Antônio Ribeiro, Silva Gabriela Gouvea
---

# Personalized music intervention protocol for robotic simulator training with detailed repertoire characterization

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A feasible protocol in which robotic-naive general surgery residents train on the RobotiX Mentor across three exercises (Pick and Place, Ring and Rail 1, Energy Dissection 1) in three runs: without music, with self-selected preferred music, and with a sealed-envelope-allocated condition. The authors conclude that "Personalized musical interventions proved feasible and can be characterized in detail, providing a methodological basis for larger, fully randomized studies that include a familiarization phase and integrate technical, physiological and cognitive outcomes." The repertoire was characterized in detail: "The 32 participants chose 31 different songs performed by 25 artists; one song was chosen independently by two participants.", with genre, origin, lyrics, and participant-perceived tempo and energy recorded.

## Design Implications

### Context
#### Requirements
- Participants without previous robotic surgery or simulator experience
- Preferred music chosen in advance by each participant and delivered via headphones at a participant-chosen volume
- A simulator recording objective performance metrics automatically
#### Constraints
- Only the third run was randomized and no familiarization run was performed, so the non-randomized runs cannot support causal inference about music
- Objective acoustic variables, sound pressure level, arousal, valence, and familiarity ratings were not recorded

### Target Learners
- General surgery residents without previous robotic experience

### Learning Goals
- Acquisition of basic robotic surgery technical skills measured by objective simulator metrics

### Claims
- [No Significant Music Effect Robotic Simulator Run3](../claims/no-significant-music-effect-robotic-simulator-run3.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Choose preferred music** (prepare): [Decision-Making](../elements/decision-making.md). Each participant selects their preferred music in advance for headphone delivery at a self-chosen volume.
2. **Simulator practice runs** (practice): [Part-task practice](../elements/part-task-practice.md). Train on the RobotiX Mentor across three exercises in three runs: without music, with self-selected preferred music, then a sealed-envelope-allocated condition.
3. **Objective skill measurement** (assess): [Assess performance](../elements/assess-performance.md). The simulator records objective performance metrics automatically to measure acquisition of basic robotic surgery skills.

## Related Designs
- 

## Examples
-

## Key Sources
- Dias Guilherme Corvello, Guiu Ramon Jorge, Silva Pedro Henrique Alves, de Andrade Heitor Zancheta, Strasser Rodrigo Tavore, da Silva Costa Carlos Dario, Filho Marco Antônio Ribeiro, Silva Gabriela Gouvea (2026). The influence of music on technical skill in robotic surgery among general surgery residents: a simulation-based experimental study. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-026-04100-2
