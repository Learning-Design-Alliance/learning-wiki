---
type: design
id: taste-constructivist-celestial-sphere-design-pattern
title: TASTE learning module and planetarium sequence built on constructivist design principles with hands-on celestial-sphere models
description: "The intervention is a learning sequence of an 80-minute school module, two planetarium workshops and a dome presentation, built on design principles \"related to a constructivist learning perspective\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: bekaert-2024
    resource: "https://arxiv.org/abs/2405.19741"
    title: "Bekaert, H., Van Dooren, W., Van Winckel, H., Poessei, M., Thiering, I., Nicolini, M., Artioli, E., Avgerinou, D., Balla, E., & De Cock, M. (2024). Teaching the apparent motion of Sun and stars across four European countries. https://arxiv.org/abs/2405.19741"
    author: "Bekaert, H., Van Dooren, W., Van Winckel, H., Poessei, M., Thiering, I., Nicolini, M., Artioli, E., Avgerinou, D., Balla, E., & De Cock, M"
---

# TASTE learning module and planetarium sequence built on constructivist design principles with hands-on celestial-sphere models

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The intervention is a learning sequence of an 80-minute school module, two planetarium workshops and a dome presentation, built on design principles "related to a constructivist learning perspective". It systematically explains Sun-star similarities and differences, encourages students to "think in and switch between different reference systems: the geocentric point of view and the allocentric point of view", introduces a physical 3D celestial-sphere model step by step, and minimises teacher instruction while students discuss and make mental models explicit. Materials were iteratively refined through two test runs with a shared protocol across countries.

## Design Implications

### Context
#### Requirements
- Activities assume no specific prior knowledge and must be accessible to 13-18 year olds
- The school module must fit two 40-minute lessons; planetarium activities must not exceed 4 hours
- All activities are hands-on and presented in the students' native language
#### Constraints
- The dome presentation only shows the geocentric point of view so it can run in both analogue and digital planetariums

### Target Learners
- secondary school students aged 13-17 in Belgium, Germany, Greece and Italy

### Learning Goals
- understanding the apparent daily and annual motion of the Sun and stars
- switching between geocentric and allocentric frames of reference

### Claims
- [Taste Similar Limited Learning Gains Both Treatments](../claims/taste-similar-limited-learning-gains-both-treatments.md) [+M]
- [No Gain Observer Position Questions](../claims/no-gain-observer-position-questions.md) [-M]

## Patterns Used
- [Dual-Perspective Modeling (cycling between embedded and external viewpoints)](../patterns/dual-perspective-modeling.md): cycling students between the embedded geocentric view of the sky (dome presentation, everyday Sun/star motion) and an external allocentric view built with the hands-on 3D celestial-sphere model, with explicit mapping between the two reference frames

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Dome presentation** (Immerse): [Simulation](../elements/simulation.md). Shows students the embedded geocentric view of the sky in the planetarium dome.
2. **School module** (Build): [Concrete Modeling](../elements/concrete-modeling.md). Walks students through a physical 3D celestial-sphere model step by step to build the external allocentric view.
3. **Frame switching** (Relate): [Perspective-Taking](../elements/perspective-taking.md). Has students move between the geocentric and allocentric reference systems and map them onto each other.
4. **Planetarium workshops** (Consolidate): [Knowledge-Building Discourse](../elements/knowledge-building-discourse.md). Students discuss and make their mental models explicit with minimal teacher instruction.

## Related Designs
- 

## Examples
-

## Key Sources
- Bekaert, H., Van Dooren, W., Van Winckel, H., Poessei, M., Thiering, I., Nicolini, M., Artioli, E., Avgerinou, D., Balla, E., & De Cock, M. (2024). Teaching the apparent motion of Sun and stars across four European countries. https://arxiv.org/abs/2405.19741
