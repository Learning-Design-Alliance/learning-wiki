---
type: design
id: remote-quantum-computing-spin-correlation-exercise
title: Remote quantum-computing exercises as a route to conceptual understanding of spin correlations and entanglement
description: The article proposes a learning design in which students first derive spin correlation functions analytically, then build quantum circuits that create the states and rotate measurement bases, and finally estimate expe...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: jed-brody-2021
    resource: "https://doi.org/10.1119/10.0001967"
    title: "Jed Brody, and Gavin Guzman. (2021). Calculating spin correlations with a quantum computer. American Journal of Physics 89, 35 (2021). https://doi.org/10.1119/10.0001967"
    author: Jed Brody, and Gavin Guzman
---

# Remote quantum-computing exercises as a route to conceptual understanding of spin correlations and entanglement

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article proposes a learning design in which students first derive spin correlation functions analytically, then build quantum circuits that create the states and rotate measurement bases, and finally estimate expectation values from repeated runs on real quantum processors. The authors state that "This exercise is ideal for remote learning and generates data with real quantum mechanical systems that are impractical to investigate in the local laboratory." The experiments "illuminate general features of quantum mechanical systems that are otherwise difﬁcult to access."

## Design Implications

### Context
#### Requirements
- Access to the free IBM Quantum Experience platform for designing and testing real quantum circuits remotely
- Students must calculate multipartite spin correlation functions and design and analyze quantum circuits
#### Constraints
- The IBM qubit is not a spin-1/2 particle; the same mathematics applies only because both are two-state systems
- Measurements on the platform are limited to the computational basis, so arbitrary-basis measurement requires rotation operators

### Target Learners
- undergraduate physics students

### Learning Goals
- calculation of multipartite spin correlation functions
- design and analysis of quantum circuits
- remote measurement with real quantum processors
- conceptual understanding of total spin, spin components, and entanglement

### Claims
- Ibm Quantum Processor Spin Correlations Match Theory [+M]
- W State Correlation Extrema Confirmed Experiment [+M]

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): sequencing the unit so students ground in theory by deriving spin correlation functions analytically, practice by building and testing quantum circuits on the IBM platform, then authenticate by running repeated measurements on real remote quantum processors to verify their predicted expectation values

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Derive correlations** (derivation): [Practice](../elements/practice.md). Students first calculate multipartite spin correlation functions analytically for the target states.
2. **Build circuits** (construction): no wiki element named. Students build quantum circuits that create the states and rotate the measurement bases.
3. **Run on real processors** (remote measurement): [Experimentation](../elements/experimentation.md). Students estimate expectation values from repeated runs of their circuits on real quantum processors.

## Related Designs
- 

## Examples
-

## Key Sources
- Jed Brody, and Gavin Guzman. (2021). Calculating spin correlations with a quantum computer. American Journal of Physics 89, 35 (2021). https://doi.org/10.1119/10.0001967
