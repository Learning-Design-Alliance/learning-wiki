---
type: design
id: verlaine-poem-vr-environment
title: Poem-tailored VR virtual environment for poetry memorization
description: "A Unity-built virtual environment designed to support memorization of Verlaine's poem \"Après trois ans,\" containing the poem's notable elements (old tree, statue, arbor, fountain) with morning-light lighting, ambient..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: reynaert-v-2024
    resource: "https://doi.org/10.3389/feduc.2024.1463635"
    title: "Reynaert V, Possik J, Demarey C, Kieken D, Abert B and De Witte B (2024) Immersive poetry learning: a field study with middle school students. Front. Educ. 9:1463635. https://doi.org/10.3389/feduc.2024.1463635"
    author: Reynaert V, Possik J, Demarey C, Kieken D, Abert B and De Witte B
---

# Poem-tailored VR virtual environment for poetry memorization

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A Unity-built virtual environment designed to support memorization of Verlaine's poem "Après trois ans," containing the poem's notable elements (old tree, statue, arbor, fountain) with morning-light lighting, ambient sounds, and male/female text-to-speech recordings selectable by the learner. The artists "were thus instructed to include as many clues and graphical elements from the poem as possible," and a UI near the ground launched recordings. It was used by the VR group during 10-minute learning sessions in a real classroom.

## Design Implications

### Context
#### Requirements
- HMD (PICO 4 Enterprise) and noise-canceling headphones; audio recordings of the poem; content aligned with the specific poem to be memorized
#### Constraints
- The article notes the graphical content may have induced perception bias: VR students substituted "fountain" for the poem's "water jet," suggesting the environment aided contextual recall but not precise word recall

### Target Learners
- middle school students (eighth grade)

### Learning Goals
- memorization of a French poem

### Claims
- [Vr No Memorization Advantage](../claims/vr-no-memorization-advantage.md) [-M]
- [Vr Poetry Higher Motivation](../claims/vr-poetry-higher-motivation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the VR environment** (set up): no wiki element named. Put on the HMD and noise-canceling headphones to enter the poem environment in the classroom.
2. **Explore the poem's setting** (immerse): [Visual Imagery](../elements/visual-imagery.md). Move through a scene built from the poem's notable elements as graphical clues.
3. **Play the poem recordings** (present): no wiki element named. Launch male or female text-to-speech recordings of the poem from the UI near the ground.
4. **Memorize the poem** (memorize): no wiki element named. Spend the ten-minute session memorizing 'Après trois ans' with the environment's support.

## Related Designs
- 

## Examples
-

## Key Sources
- Reynaert V, Possik J, Demarey C, Kieken D, Abert B and De Witte B (2024) Immersive poetry learning: a field study with middle school students. Front. Educ. 9:1463635. https://doi.org/10.3389/feduc.2024.1463635
