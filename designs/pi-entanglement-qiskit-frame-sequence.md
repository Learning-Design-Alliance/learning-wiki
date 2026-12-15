---
type: design
id: pi-entanglement-qiskit-frame-sequence
title: Thirty-frame PI sequence teaching entanglement coding in Qiskit for early-stage quantum software engineers
description: The article provides a toy-sized example PI sequence of 30 frames (Figs.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: richard-a-wolf-2023
    resource: "https://arxiv.org/abs/2312.10020"
    title: "Richard A. Wolf, Sho Araiba. (2023). A brief overview of programmed instructions for quantum software education. https://arxiv.org/abs/2312.10020"
    author: Richard A. Wolf, Sho Araiba
---

# Thirty-frame PI sequence teaching entanglement coding in Qiskit for early-stage quantum software engineers

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article provides a toy-sized example PI sequence of 30 frames (Figs. 1-30) designed to teach generalist engineers with some previous exposure to quantum programming how to code entangled circuits using Qiskit. Learners must discriminate gate families that allow entanglement, identify entangleable systems, translate between circuit diagrams and code, and write circuits meeting given requirements. Solutions to the frames are provided in an annex.

## Design Implications

### Context
#### Requirements
- Prerequisites are assumed from prior PI sessions: quantum circuits, single and two-qubit gates (X, Z, H, CX, CZ), superposition, bracket notation, and the conventional initial state
#### Constraints
- The approach relies purely on the engineering aspects of quantum programming and makes no assumption about theoretical proficiency, which is treated as a separate piece of knowledge

### Target Learners
- early-stage generalist engineers with some previous exposure to quantum programming

### Learning Goals
- coding entangled quantum circuits in Qiskit
- discriminating entangling from non-entangling gates and circuits

### Claims
- 

## Patterns Used
- [Programmed Instruction](../patterns/programmed-instruction.md): structuring the Qiskit entanglement-coding lesson as a 30-frame sequence with active responses per frame and annexed solutions for immediate confirmation

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Discriminate entangling gates** (discriminate): [Practice](../elements/practice.md). Learners discriminate gate families that allow entanglement from non-entangling ones.
2. **Identify entangleable systems** (identify): [Practice](../elements/practice.md). Learners identify which systems can be entangled.
3. **Translate diagrams and code** (translate): [Practice](../elements/practice.md). Learners translate between circuit diagrams and Qiskit code.
4. **Write circuits to requirements** (construct): [Practice](../elements/practice.md). Learners write circuits meeting given requirements.
5. **Check annex solutions** (verify): no wiki element named. Learners check their frame responses against the provided solutions.

## Related Designs
- Pi Four Component Frame Pattern

## Examples
-

## Key Sources
- Richard A. Wolf, Sho Araiba. (2023). A brief overview of programmed instructions for quantum software education. https://arxiv.org/abs/2312.10020
