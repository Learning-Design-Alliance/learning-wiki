---
type: design
id: cardboard-disk-box-model-entropy
title: Cardboard-disk box model representing molecules and glass halves to teach entropy probabilistically
description: The model represents a sample of 40 molecules (20 of liquid A, 20 of liquid B) with cardboard disks whose two coloured sides encode which half of the glass the molecule occupies.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: tommaso-castellani-2014
    resource: "https://arxiv.org/abs/1409.2251"
    title: "Tommaso Castellani. (2014). A model for discussing entropy and time reversibility. arXiv preprint. https://arxiv.org/abs/1409.2251"
    author: Tommaso Castellani
---

# Cardboard-disk box model representing molecules and glass halves to teach entropy probabilistically

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The model represents a sample of 40 molecules (20 of liquid A, 20 of liquid B) with cardboard disks whose two coloured sides encode which half of the glass the molecule occupies. Shuffling the box simulates thermal motion after a separating film is removed, and students count disks to see the mixture. The author states the model 'aims to reproduce the probabilistic aspects of the mental experiment of the glass' and stresses it is 'not a realistic description of the real glass' but deals with the same probabilistic problems.

## Design Implications

### Context
#### Requirements
- A box large enough to hold all 40 disks on its bottom surface, disks marked with distinct colours for liquid and half of the glass, and discussion of what the word model means
#### Constraints
- The article states the model is not a realistic description of the real glass; it deals with the same probabilistic problems shown in an immediate way

### Target Learners
- secondary school students

### Learning Goals
- understanding entropy and the statistical basis of the second law of thermodynamics
- connecting macroscopic and microscopic descriptions

### Claims
- Separation Probability 350000 Years [+M]
- Macroscopic States Microstate Counts Increase [+M]

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): having students shuffle a cardboard-disk box whose colored-side rules reproduce the probabilistic mixing of molecules in the glass, then count disks to observe the emergent mixture

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set up the separated state** (represent): [Concrete Modeling](../elements/concrete-modeling.md). Lay out 40 cardboard disks whose two coloured sides encode which half of the glass each of the 20 liquid-A and 20 liquid-B molecules occupies.
2. **Clarify what a model is** (frame): no wiki element named. Discuss what the word model means for this stand-in that is not the real glass.
3. **Shuffle the box** (simulate): [Simulation](../elements/simulation.md). Shuffle the disks to simulate thermal motion once the separating film is removed.
4. **Count the mixture** (observe): [Data Analysis](../elements/data-analysis.md). Count the disks to see how the two liquids have mixed.
5. **Interpret the probabilities** (interpret): no wiki element named. Read the mixed outcome as the same probabilistic problems posed by the mental experiment of the glass, grounding entropy statistically.

## Related Designs
- 

## Examples
-

## Key Sources
- Tommaso Castellani. (2014). A model for discussing entropy and time reversibility. arXiv preprint. https://arxiv.org/abs/1409.2251
