---
type: design
id: vr-interactable-programming-objects-app
title: Dual-version VR programming app with interactable objects for basic CS concepts (Meta Quest 2, Unity)
description: A researcher-built Unity VR application for stand-alone Meta Quest 2 headsets that guides novices through a tutorial and four levels covering data types, sequences, arithmetic, string concatenation, Booleans, logical...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: kevin-baron-2024
    resource: "https://ischool.uw.edu"
    title: "Kevin Baron. (2024). Comparing Visual Metaphors with Textual Code For Learning Basic Computer Science Concepts in Virtual Reality. UW iSchool, March 2024. https://ischool.uw.edu"
    author: Kevin Baron
---

# Dual-version VR programming app with interactable objects for basic CS concepts (Meta Quest 2, Unity)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A researcher-built Unity VR application for stand-alone Meta Quest 2 headsets that guides novices through a tutorial and four levels covering data types, sequences, arithmetic, string concatenation, Booleans, logical operators, and conditionals. Subjects connect "interactive rectangular text-based objects as physical representations of functional pieces of code and raw data, such as strings, Booleans, and integers" in the text version, or 3D everyday-object visual metaphors (e.g., a printer for a print statement) in the metaphor version, then run programs and verify output on a print log panel.

## Design Implications

### Context
#### Requirements
- Meta Quest 2 headset and controller-based interaction (lasers for clicking, grabbing, teleporting)
#### Constraints
- Known bug: connecting certain programming objects could cause a memory leak and app crash; lesson material was abbreviated due to session time limits

### Target Learners
- adults new to computer programming (age 18 or older)

### Learning Goals
- basic CS concepts: data types, print statements, arithmetic and comparison, string concatenation, sequencing, nesting, and conditionals

### Claims
- [Vr Programming Both Formats Increase Self Efficacy Knowledge Pilot](../claims/vr-programming-both-formats-increase-self-efficacy-knowledge-pilot.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Tutorial** (orient): [Provide guidance](../elements/provide-guidance.md). Walks novices through an in-app tutorial before any content levels.
2. **Level progression** (sequence): no wiki element named. Moves learners through four levels of increasingly advanced basic CS content.
3. **Connect code objects** (build): [Concrete Modeling](../elements/concrete-modeling.md). Has learners connect interactive objects that stand in for code and raw data.
4. **Run and verify** (check): [Provide Feedback](../elements/provide-feedback.md). Runs the built program and checks its output on the print log panel.

## Related Designs
- 

## Examples
-

## Key Sources
- Kevin Baron. (2024). Comparing Visual Metaphors with Textual Code For Learning Basic Computer Science Concepts in Virtual Reality. UW iSchool, March 2024. https://ischool.uw.edu
