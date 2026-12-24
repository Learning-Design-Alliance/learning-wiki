---
type: design
id: qtris-controlled-x-entanglement-extension
title: Entanglement extension of QTris via the Controlled-X card and triangular-tile Bell states
description: "Entanglement is introduced into QTris by the Controlled-X card (C X), \"analogous to the CNOT gate of quantum computers\"; it is the only card acting on two cells at once, with control and target roles."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: amabile-2026
    resource: "https://arxiv.org/abs/2608.09430"
    title: "Amabile, A., Bondani, M., De Simone, I., Nazzaro, M., Viscardi, M., Hamma, A. (2026). QTris: a pedagogical board game to teach Quantum Mechanics. https://arxiv.org/abs/2608.09430"
    author: Amabile, A., Bondani, M., De Simone, I., Nazzaro, M., Viscardi, M., Hamma, A
---

# Entanglement extension of QTris via the Controlled-X card and triangular-tile Bell states

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 qualitative), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Entanglement is introduced into QTris by the Controlled-X card (C X), "analogous to the CNOT gate of quantum computers"; it is the only card acting on two cells at once, with control and target roles. Applying C X to certain control-target combinations generates four new two-cell entangled states represented by couples of signed triangular tiles, characterized by global properties of Alignment and Sign, whose color is completely unpredictable. Measurement rules give each possible result with probability 1/2, and X and Z operations change Alignment and Sign respectively.

## Design Implications

### Context
#### Requirements
- Rules for operations and color measurements on triangular states must be defined; the player must choose which cell acts as control when disentangling
#### Constraints
- A further extension introducing a third basis of Y eigenstates is deferred to a future work

### Target Learners
- high-school students

### Learning Goals
- understanding entanglement and its distinction from classical correlations

### Claims

- [Interviewed students nearly all saw that two adjacent same-orientation CNOT gates cancel (28 of 29), but only 16 of 29 answered correctly on whether an entangling circuit affects the control qubit](../claims/all-but-one-correct-three-cnot-cancellation.md) [+W]
- [Twelve of 29 interviewed students reasoned that a CNOT gate never changes the control qubit and first answered an entanglement question wrongly; the six who went on to a correct answer, some after prompting, had all activated measurement correlation](../claims/resource-c-overrides-conflicting-information.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Meet the Controlled-X card** (Introduce via analogy): [Analogies and prior knowledge activation](../elements/analogies-and-prior-knowledge-activation.md). Encounter the new two-cell card as analogous to a familiar quantum-computing gate.
2. **Generate entangled states** (Experiment): no wiki element named. Apply the C X card to different control-target combinations to produce new entangled tile couples.
3. **Measure and observe outcomes** (Observe probabilities): no wiki element named. Measure the entangled couple's color and see each result occur with equal probability.
4. **Manipulate Alignment and Sign** (Operate on states): no wiki element named. Use X and Z operations to change the global properties of the entangled states.
5. **Disentangle by choosing control** (Decide and apply): no wiki element named. Choose which cell acts as control when disentangling an entangled couple.

## Related Designs

- [Four-level structural analogy between QTris and qubit Quantum Mechanics: observables, states, unitary operations, measurement](qtris-qm-four-level-structural-analogy.md)
- [Translating quantum thought experiments into quantum circuits as an explanatory and educational framework](quantum-circuits-thought-experiment-framework.md)

## Examples
-

## Key Sources
- Amabile, A., Bondani, M., De Simone, I., Nazzaro, M., Viscardi, M., Hamma, A. (2026). QTris: a pedagogical board game to teach Quantum Mechanics. https://arxiv.org/abs/2608.09430. [doi:10.48550/arxiv.2608.09430](https://doi.org/10.48550/arxiv.2608.09430)
