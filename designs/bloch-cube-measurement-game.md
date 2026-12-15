---
type: design
id: bloch-cube-measurement-game
title: "Bloch-cube measurement game: X, Y, and Z questions with dice-rolling to enact the Born rule"
description: "A reusable lesson-level pattern in which students simulate quantum measurement with a Bloch cube: they roll the cube to set a random initial state, then answer one of three questions — \"X Question: |+x⟩ state or |−x⟩..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: jeremy-levy-and-chandralekha-singh-2024
    resource: "https://www.google.com/search?q=Teaching+Quantum+Formalism+and+Postulates+to+First-Year+Undergraduates"
    title: "Jeremy Levy and Chandralekha Singh. (2024). Teaching Quantum Formalism and Postulates to First-Year Undergraduates. https://www.google.com/search?q=Teaching+Quantum+Formalism+and+Postulates+to+First-Year+Undergraduates"
    author: Jeremy Levy and Chandralekha Singh
---

# Bloch-cube measurement game: X, Y, and Z questions with dice-rolling to enact the Born rule

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A reusable lesson-level pattern in which students simulate quantum measurement with a Bloch cube: they roll the cube to set a random initial state, then answer one of three questions — "X Question: |+x⟩ state or |−x⟩ state?" and similarly for Y and Z. If the question matches the face-up state the state is unchanged; otherwise the cube is rolled and the state changes to the positive or negative face of the asked basis. Students calculate the full probability table |⟨□|□⟩|² (Table III) from the superposition definitions, with matching outcomes 100% and non-matching outcomes 50%.

## Design Implications

### Context
#### Requirements
- Students must know the superposition definitions of |±x⟩ and |±y⟩ in the Z basis and the Born rule probability formula; a Bloch cube or a coin per student.
#### Constraints
- Probabilities are restricted to the six cube states; the article notes an alternative "would be to flip a coin".

### Target Learners
- first-year undergraduate students
- high school students

### Learning Goals
- understand probabilistic measurement outcomes
- apply the Born rule
- distinguish distinct from non-distinct states

### Claims
- 

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): students play a physical Bloch-cube game whose roll rules reproduce quantum measurement and the Born rule, then tabulate outcomes and compare them against the calculated |⟨□|□⟩|² probability table

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set random state** (Prepare): [Simulation](../elements/simulation.md). Roll the Bloch cube to set a random initial state before any question is asked.
2. **Answer a basis question** (Ask): [Conceptual Questioning](../elements/conceptual-questioning.md). Answer one of the three measurement questions, asking whether the state is the positive or negative face of the X, Y, or Z basis.
3. **Resolve by the rule** (Enact): [Learning Mechanic](../elements/learning-mechanic.md). Keep the state if the question matches the face-up state; otherwise roll and change to the positive or negative face of the asked basis.
4. **Calculate probability table** (Derive): no wiki element named. Calculate the full |⟨□|□⟩|² probability table from the superposition definitions, with matching outcomes 100% and non-matching outcomes 50%.

## Related Designs
- 

## Examples
-

## Key Sources
- Jeremy Levy and Chandralekha Singh. (2024). Teaching Quantum Formalism and Postulates to First-Year Undergraduates. https://www.google.com/search?q=Teaching+Quantum+Formalism+and+Postulates+to+First-Year+Undergraduates
