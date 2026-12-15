---
type: design
id: minimal-working-programs-scaffold
title: Minimal working programs plus pre-class code-reading homework as scaffolds for introductory computational modeling
description: This pattern scaffolds computational instruction by having students first read and interpret already-written code in pre-class homework, then extend minimal working programs during group projects rather than writing c...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: marcos-d-caballero-2017
    resource: "https://pcubed.pa.msu.edu"
    title: "Marcos D. Caballero, Michael J. Obsniuk, Paul W. Irving. (2017). Teaching Computation in Introductory Physics using Complex Problems. https://pcubed.pa.msu.edu"
    author: Marcos D. Caballero, Michael J. Obsniuk, Paul W. Irving
---

# Minimal working programs plus pre-class code-reading homework as scaffolds for introductory computational modeling

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
This pattern scaffolds computational instruction by having students first read and interpret already-written code in pre-class homework, then extend minimal working programs during group projects rather than writing code from a blank screen. The article states that scaffolds such as pre-class homework and minimal working programs let students engage with the central aspects of computational modeling in mechanics: working with model parameters and initial conditions and constructing the loop that does the motion prediction. Tutors guide students to first reproduce analytical results in code before adding complexity such as air resistance.

## Design Implications

### Context
#### Requirements
- Pre-class homework focused on identifying and interpreting already written code
- Minimal working programs provided as starting points for projects
- Tutor guidance to check the simplest model before adding complexity
#### Constraints
- Students never write a computational model from scratch, which the authors chose intentionally given that less than 10% of students had prior computational modeling experience

### Target Learners
- introductory physics students with little or no prior programming experience

### Learning Goals
- interpreting VPython code
- constructing Euler-Cromer integration loops
- iterative prediction of motion

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class code reading** (prepare): [Worked Examples](../elements/worked-examples.md). Read and interpret already-written code in pre-class homework before class.
2. **Extend minimal working programs** (practice): [Guided Practice](../elements/guided-practice.md). Extend provided minimal working programs during group projects rather than writing code from a blank screen.
3. **Reproduce analytical results** (verify): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). First reproduce known analytical results in code before adding any complexity.
4. **Add complexity with tutor guidance** (extend): [Provide guidance](../elements/provide-guidance.md). Work with tutor guidance to check the simplest model before adding complexity.

## Related Designs
- 

## Examples
-

## Key Sources
- Marcos D. Caballero, Michael J. Obsniuk, Paul W. Irving. (2017). Teaching Computation in Introductory Physics using Complex Problems. https://pcubed.pa.msu.edu
