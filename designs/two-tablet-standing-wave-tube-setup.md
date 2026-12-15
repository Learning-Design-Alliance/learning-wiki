---
type: design
id: two-tablet-standing-wave-tube-setup
title: Two-tablet experimental setup for visualising standing-wave pressure and air-displacement profiles in a semi-open tube
description: A low-cost arrangement using two tablets (or smartphones), a glass tube open at one end and closed at the other, a speaker, a microphone taped to a wooden rod, a tape measure, and small styrofoam balls.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: l-p-vieira-2013
    resource: "https://arxiv.org/abs/1308.0822"
    title: "L. P. Vieira, D. F. Amaral and V. O. M. Lara. (2013). Ondas sonoras estacionárias em um tubo: análise de problemas & sugestões. https://arxiv.org/abs/1308.0822"
    author: L. P. Vieira, D. F. Amaral and V. O. M. Lara
---

# Two-tablet experimental setup for visualising standing-wave pressure and air-displacement profiles in a semi-open tube

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A low-cost arrangement using two tablets (or smartphones), a glass tube open at one end and closed at the other, a speaker, a microphone taped to a wooden rod, a tape measure, and small styrofoam balls. One tablet runs the free app SGenerator Lite as a signal generator driving the speaker; the other runs the free app oScope Lite with the microphone, which is moved along the tube to reveal maxima and minima of the pressure-variation profile. Styrofoam balls spaced along the tube visualise air displacement, requiring a speaker of around 10 W. The authors note "ela pode ser reproduzida n˜ao s´o em um laborat´orio, mas tamb´em em sala de aula e outros ambientes".

## Design Implications

### Context
#### Requirements
- Tablets or smartphones with the required apps (SGenerator Lite and oScope Lite) installed and working; a speaker of reasonable power around 10 W and sufficiently spaced styrofoam balls so their inertia does not hinder their movement.
#### Constraints
- Demonstrated for a semi-open tube; the same experiment could be reproduced in a tube open at both ends but was not done here, and a fully closed tube would require somewhat greater sophistication.

### Target Learners
- mid-level and higher-education physics students

### Learning Goals
- visualising pressure-variation and air-displacement profiles of harmonic modes of stationary sound waves in a tube

### Claims
- Harmonic Profiles Observed 404 1212 Hz [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Set up the apparatus** (prepare): no wiki element named. Install SGenerator Lite and oScope Lite and arrange the tube, ~10 W speaker, microphone rod, and spaced styrofoam balls.
2. **Drive the standing wave** (generate): no wiki element named. Run SGenerator Lite on one tablet as a signal generator driving the speaker in the semi-open tube.
3. **Probe the pressure profile** (measure): [Experimentation](../elements/experimentation.md). Move the microphone along the tube while oScope Lite on the second tablet reveals maxima and minima of the pressure-variation profile.
4. **See the air displacement** (visualise): [Concrete Modeling](../elements/concrete-modeling.md). Watch the styrofoam balls spaced along the tube move to show the air-displacement profile of the harmonic mode.

## Related Designs
- 

## Examples
-

## Key Sources
- L. P. Vieira, D. F. Amaral and V. O. M. Lara. (2013). Ondas sonoras estacionárias em um tubo: análise de problemas & sugestões. https://arxiv.org/abs/1308.0822
