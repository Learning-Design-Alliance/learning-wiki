---
type: design
id: bim-vr-farnsworth-prototype
title: BIM+VR Farnsworth House gamified precedent-study prototype
description: A Unity game-engine prototype in which users explore an architectural precedent (the Farnsworth House) in first-person VR, watch an in-game video narration, practice object interaction, then complete assemblage tasks...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: hassan-anifowose-2021
    resource: "https://youtu.be/_le_EpDeS9s"
    title: "Hassan Anifowose, Wei Yan, Manish Dixit. (2021). Using Game Engine for Visualization in Architectural & Construction Education. ACADIA 2021. https://youtu.be/_le_EpDeS9s"
    author: Hassan Anifowose, Wei Yan, Manish Dixit
---

# BIM+VR Farnsworth House gamified precedent-study prototype

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A Unity game-engine prototype in which users explore an architectural precedent (the Farnsworth House) in first-person VR, watch an in-game video narration, practice object interaction, then complete assemblage tasks using LOD 200 LEGO components and LOD 300 precise-geometry components. The model was built in Autodesk Revit, abstract concepts modeled in Rhinoceros, and merged in Unity with the SteamVR plugin. The authors state it "provides a less costly approach and improved accessibility to well-known architectural precedents with a potential for learning and engagement."

## Design Implications

### Context
#### Requirements
- VR hardware and a game-engine environment (Unity with SteamVR plugin); BIM models prepared in Autodesk Revit and Rhinoceros
#### Constraints
- Limitations included difficulty generating custom scripts and retention of BIM geometry data in Unity when converting Revit objects to game objects

### Target Learners
- architecture and construction students
- users without formal architectural or construction education

### Learning Goals
- understanding architectural precedent tectonics and design principles
- building composition and assemblage knowledge

### Claims
- [Abstract Concepts Vr Precedent Faster Assemblage](../claims/abstract-concepts-vr-precedent-faster-assemblage.md) [+W]
- [Snap Features Improve Assemblage Completion](../claims/snap-features-improve-assemblage-completion.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **VR precedent exploration** (explore): [Simulation](../elements/simulation.md). Explore the Farnsworth House architectural precedent in first-person VR.
2. **In-game video narration** (present): [Conceptual Overviews](../elements/conceptual-overviews.md). Watch an in-game video narration of the precedent.
3. **Object interaction practice** (practice): [Part-task practice](../elements/part-task-practice.md). Practice object interaction before moving on to assemblage.
4. **Assemblage tasks** (apply): [Application](../elements/application.md). Complete assemblage tasks using LOD 200 LEGO components and LOD 300 precise-geometry components.

## Related Designs
- 

## Examples
-

## Key Sources
- Hassan Anifowose, Wei Yan, Manish Dixit. (2021). Using Game Engine for Visualization in Architectural & Construction Education. ACADIA 2021. https://youtu.be/_le_EpDeS9s
