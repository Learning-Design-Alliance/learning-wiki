---
type: design
id: variable-coupling-pendulum-apparatus
title: Variable-coupling coupled pendulum apparatus with sliding twisted-wire connector
description: "A coupled pendulum apparatus with two bobs on a common rail, coupled by \"a short twisted piece of wire that can be slid up or down to quickly alter the coupling strength.\" When b=0 the pendula are uncoupled; increasin..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: neil-g-r-broderick-2026
    resource: "https://arxiv.org/abs/2605.30598"
    title: "Neil G. R. Broderick, Benjamin Pollard, Karthik Sivasubramanian, and Marc Lescano, Chengjie Chen. (2026). A new (old?) coupled pendulum experiment. https://arxiv.org/abs/2605.30598"
    author: Neil G. R. Broderick, Benjamin Pollard, Karthik Sivasubramanian, and Marc Lescano, Chengjie Chen
---

# Variable-coupling coupled pendulum apparatus with sliding twisted-wire connector

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A coupled pendulum apparatus with two bobs on a common rail, coupled by "a short twisted piece of wire that can be slid up or down to quickly alter the coupling strength." When b=0 the pendula are uncoupled; increasing b increases coupling. Students displace a bob and record oscillations with Tracker video analysis, with the time trace showing "the presence of the beating between the normal modes of the system." The apparatus "can be easily assembled in virtually any lab from the high school level on up."

## Design Implications

### Context
#### Requirements
- A rigid steel frame to minimise unwanted coupling through the frame: "the apparatus was constructed from steel with typical cross-sectional dimensions of 4 - 5 mm"
#### Constraints
- Fishing-line strings have elasticity, so "the high frequency pendulum mode can easily be confused with a standing wave created in the string"

### Target Learners
- beyond-first-year undergraduate physics laboratory students

### Learning Goals
- normal modes and beat frequencies
- experimental modeling
- computational thinking

### Claims
- Slow Even Mode Depends On Coupling Length [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Vary the coupling** (manipulate): [Experimentation](../elements/experimentation.md). Slide the twisted-wire connector up or down to set the coupling strength between the two pendula.
2. **Displace and record** (generate and capture): [Experimentation](../elements/experimentation.md). Displace a bob and record the resulting oscillations using Tracker video analysis.
3. **Read the time trace** (analyze): [Data Analysis](../elements/data-analysis.md). Examine the recorded time trace to see the beating between the system's normal modes.

## Related Designs
- 

## Examples
-

## Key Sources
- Neil G. R. Broderick, Benjamin Pollard, Karthik Sivasubramanian, and Marc Lescano, Chengjie Chen. (2026). A new (old?) coupled pendulum experiment. https://arxiv.org/abs/2605.30598
