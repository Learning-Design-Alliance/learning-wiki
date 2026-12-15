---
type: design
id: mathematica-quantum-mechanics-students-manual
title: "A student's manual with embedded Mathematica source code notebooks for direct reader evaluation"
description: "A book accompanying a yearly one-semester lecture at the Department of Physics, University of Basel, aimed at \"Master's and PhD students in physics and related ﬁelds\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: schmied-2019
    resource: "https://arxiv.org/abs/1403.7050"
    title: "Schmied, R. (2019). Using Mathematica for Quantum Mechanics: A Student's Manual. University of Basel. https://arxiv.org/abs/1403.7050"
    author: Schmied, R
---

# A student's manual with embedded Mathematica source code notebooks for direct reader evaluation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A book accompanying a yearly one-semester lecture at the Department of Physics, University of Basel, aimed at "Master's and PhD students in physics and related ﬁelds". It teaches quantum mechanics through Mathematica implementations, with embedded source code files that the reader can directly evaluate: "Some sections of this book contain embedded Mathematica source code ﬁles, for direct evaluation by the reader". A list of attached notebooks is provided, and exercises follow most sections.

## Design Implications

### Context
#### Requirements
- A PDF reader supporting embedded files is needed to open the double-clickable source code links; the article recommends Adobe Acrobat Reader otherwise
#### Constraints
- Written in the Wolfram language of Mathematica version 11, though the author notes other languages such as Matlab or Python may be used with suitable translation

### Target Learners
- Master's and PhD students in physics and related fields

### Learning Goals
- quantum mechanics concepts including states, operators, spin systems, real-space quantum motion, and quantum circuits

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Read the section** (instruct): no wiki element named. Studies the manual's sections teaching quantum mechanics concepts.
2. **Evaluate the notebook** (explore): [Simulation](../elements/simulation.md). Directly evaluates the embedded Mathematica source code files attached to the section.
3. **Work the exercises** (practice): [Practice Testing](../elements/practice-testing.md). Solves the exercises that follow the section.

## Related Designs
- 

## Examples
-

## Key Sources
- Schmied, R. (2019). Using Mathematica for Quantum Mechanics: A Student's Manual. University of Basel. https://arxiv.org/abs/1403.7050. [doi:10.1007/978-981-13-7588-0](https://doi.org/10.1007/978-981-13-7588-0)
