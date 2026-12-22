---
type: design
id: vrrt-reaction-wall-protocol
title: "VRRT: a VR-based cognitive-motor dual-task reaction training protocol using commercial hardware and software"
description: "VRRT is a five-week VR training protocol built on the \"reaction wall\" exercise of the Rezzil Player software on a Meta Quest 2 headset, chosen because it \"includes simultaneous motor and cognitive exercises with incre..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: casella-2024
    resource: "https://doi.org/10.3390/brainsci14070663"
    title: "Casella, A.; Panacci, C.; Aydin, M.; Lucia, S.; Di Bello, B.; Di Russo, F. (2024). Effects of a Virtual Reality Reaction Training Protocol on Physical and Cognitive Skills of Young Adults and Their Neural Correlates: A Randomized Controlled Trial Study. Brain Sci. 14(7), 663. https://doi.org/10.3390/brainsci14070663"
    author: Casella, A.; Panacci, C.; Aydin, M.; Lucia, S.; Di Bello, B.; Di Russo, F
---

# VRRT: a VR-based cognitive-motor dual-task reaction training protocol using commercial hardware and software

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
VRRT is a five-week VR training protocol built on the "reaction wall" exercise of the Rezzil Player software on a Meta Quest 2 headset, chosen because it "includes simultaneous motor and cognitive exercises with incremental cognitive and motor loads". Participants touch red and blue stimuli with the right and left hands as quickly as possible, with stimulus position varying randomly. Difficulty increases across four grid sizes (from 3 × 3 to 20 × 4, subtending 30° to 360°) and two levels in which stimulus duration and interstimulus interval either are fixed or decrease proportionally to the subject's response speed. The experimental group performed five 30-minute sessions, once a week.

## Design Implications

### Context
#### Requirements
- Requires a commercial VR headset and software (Meta Quest 2 with Rezzil Player) and graded difficulty levels to balance motor and cognitive load
#### Constraints
- Using a commercial application, the training scenarios could only be minimally modified to obtain the desired balance between motor and cognitive loads; prolonged VR use may cause cybersickness, monitored with regular breaks

### Target Learners
- young healthy adults (university students)

### Learning Goals
- faster motor reaction time
- faster cognitive response time
- enhanced anticipatory motor and cognitive brain preparation

### Claims
- [Vrrt Improves Sprint Reaction Time](../claims/vrrt-improves-sprint-reaction-time.md) [+M]
- [Vrrt Improves Cognitive Response Time](../claims/vrrt-improves-cognitive-response-time.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Reaction wall drill** (practice): no wiki element named. React to randomly placed red and blue stimuli with the corresponding hand as fast as possible.
2. **Graded difficulty** (escalation): [Graded Exposure](../elements/graded-exposure.md). Advance through larger stimulus grids and tighter stimulus timing as training progresses.
3. **Regular breaks** (safety): no wiki element named. Pause training at intervals so cybersickness from prolonged VR use stays monitored.
4. **Weekly sessions** (scheduling): no wiki element named. Repeat the training in five 30-minute sessions spread once a week.

## Related Designs
- 

## Examples
-

## Key Sources
- Casella, A.; Panacci, C.; Aydin, M.; Lucia, S.; Di Bello, B.; Di Russo, F. (2024). Effects of a Virtual Reality Reaction Training Protocol on Physical and Cognitive Skills of Young Adults and Their Neural Correlates: A Randomized Controlled Trial Study. Brain Sci. 14(7), 663. https://doi.org/10.3390/brainsci14070663
