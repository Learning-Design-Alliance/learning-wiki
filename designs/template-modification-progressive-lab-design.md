---
type: design
id: template-modification-progressive-lab-design
title: "Progressive template-modification lab design: run a template, then modify and extend it"
description: Across the labs, students first load and run a provided template program, then modify it to explore variations, and finally extend it with their own code.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: janche-sang-2025
    resource: "https://arxiv.org/abs/2308.14002"
    title: "Janche Sang, Chansu Yu. (2025). Hands-on Quantum Programming Labs for EECS Students. arXiv. https://arxiv.org/abs/2308.14002"
    author: Janche Sang, Chansu Yu
---

# Progressive template-modification lab design: run a template, then modify and extend it

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Across the labs, students first load and run a provided template program, then modify it to explore variations, and finally extend it with their own code. In the BB84 lab, students run a template with n = 4 "a small value so students can trace the executions easily," mark same-basis bit positions, add code to select and compare half the same-basis bits, then increase n to 1000 to verify the program scales. Later experiments add Eve's interception to previously built programs.

## Design Implications

### Context
#### Requirements
- Program templates provided in Jupyter Notebook cells
- Step-by-step handouts with students recording and explaining results in lab reports
#### Constraints
- 

### Target Learners
- EECS senior undergraduate students

### Learning Goals
- quantum protocol implementation
- program tracing and verification

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Run the template** (orient): no wiki element named. Students load and run the provided template program.
2. **Trace a small run** (trace): no wiki element named. Students run the template with n = 4 so executions can be traced easily.
3. **Modify the template** (modify): [Guided Practice](../elements/guided-practice.md). Students mark same-basis bit positions and add code to select and compare half of them.
4. **Scale up and verify** (verify): [Experimentation](../elements/experimentation.md). Students increase n to 1000 to verify the program scales.
5. **Extend with own code** (extend): [Practice](../elements/practice.md). Students extend the program with their own code, later adding Eve's interception to previously built programs.

## Related Designs
- 

## Examples
-

## Key Sources
- Janche Sang, Chansu Yu. (2025). Hands-on Quantum Programming Labs for EECS Students. arXiv. https://arxiv.org/abs/2308.14002
