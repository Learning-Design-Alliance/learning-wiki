---
type: design
id: chsh-card-game-demonstration
title: "CHSH card game demonstrating Bell's inequality with classical objects"
description: A card game in which two decks of cards are dealt to Alice and Bob, each card carrying two dichotomous properties (back colour and front colour) coded as ±1.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: valentina-de-renzi-2025
    resource: "https://arxiv.org/abs/2502.18543"
    title: "Valentina De Renzi, Matteo G. A. Paris, Maria Bondani. (2025). From Staging to Insight: An Educational Path to Understanding Bell's Inequalities. https://arxiv.org/abs/2502.18543"
    author: Valentina De Renzi, Matteo G. A. Paris, Maria Bondani
---

# CHSH card game demonstrating Bell's inequality with classical objects

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A card game in which two decks of cards are dealt to Alice and Bob, each card carrying two dichotomous properties (back colour and front colour) coded as ±1. Because the system is classical, both properties can be measured on every card, so players can compute Si for each pair and see that "Si can assume only the values ±2", making the bound |⟨S⟩| ≤ 2 evident. The game is described as "an elementary way to show CHSH inequality, accessible to anyone who knows how to calculate mean values", and it introduces perfect correlation (⟨S⟩ = 2), perfect anticorrelation (⟨S⟩ = −2) and no correlation (⟨S⟩ = 0).

## Design Implications

### Context
#### Requirements
- A dealer (Charlie) preparing two decks of N cards whose pairs carry the correlations of interest, and players able to calculate mean values
#### Constraints
- The game relies on a gimmick: measuring all quantities at once is possible only because the system is classical; in a true experiment ⟨S⟩ is obtained by averaging each product column, and in the quantum case Si cannot be evaluated

### Target Learners
- high-school students
- general public

### Learning Goals
- understand the CHSH formulation of Bell's inequalities
- distinguish classical from quantum correlations

### Claims
- 

## Patterns Used
- [Analog Enactment Game](../patterns/analog-enactment-game.md): using a physical card game with two dichotomous card properties to reproduce classical CHSH correlations, having players enact the game and then compute and compare mean S values to see the |⟨S⟩| ≤ 2 bound

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Dealt the decks** (setup): [Concrete Modeling](../elements/concrete-modeling.md). Receive two dealt decks whose paired cards carry the correlations of interest.
2. **Measure both properties** (observe): no wiki element named. Read each card's back colour and front colour as ±1 values.
3. **Compute Si per pair** (calculate): [Data Analysis](../elements/data-analysis.md). Compute Si for each dealt pair of cards.
4. **Average and see the bound** (reveal): no wiki element named. Calculate the mean ⟨S⟩ and see that only ±2 occur, making the CHSH bound evident.
5. **Meet the correlation cases** (interpret): no wiki element named. Encounter perfect correlation, perfect anticorrelation and no correlation as outcomes of the game.

## Related Designs
- 

## Examples
-

## Key Sources
- Valentina De Renzi, Matteo G. A. Paris, Maria Bondani. (2025). From Staging to Insight: An Educational Path to Understanding Bell's Inequalities. https://arxiv.org/abs/2502.18543
