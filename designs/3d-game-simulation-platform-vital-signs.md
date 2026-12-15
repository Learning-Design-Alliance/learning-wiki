---
type: design
id: 3d-game-simulation-platform-vital-signs
title: Web-based 3D game-based simulation platform for vital signs skills
description: A game-based simulation application developed with 3D animation technology for teaching blood pressure measurement, radial and apical pulse assessment, body temperature measurement, and respiratory rate counting.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: tanrıkulu-f-2025
    resource: "https://doi.org/10.1186/s12909-025-07980-4"
    title: "Tanrıkulu F, Gündoğdu H, Erol F, Dikmen Y. (2025). A comparison of 3D game-based simulation versus traditional methods in vital signs education. BMC Medical Education. https://doi.org/10.1186/s12909-025-07980-4"
    author: Tanrıkulu F, Gündoğdu H, Erol F, Dikmen Y
---

# Web-based 3D game-based simulation platform for vital signs skills

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A game-based simulation application developed with 3D animation technology for teaching blood pressure measurement, radial and apical pulse assessment, body temperature measurement, and respiratory rate counting. Built with Blender, MetaHuman, motion capture, and Unreal Engine 5 on a WordPress web side with a MySQL database, it comprised an educational video module and a game module: "The website had an educational module to watch videos created with 3D animation technology and a game module to reinforce what they had learned by playing games." Embedded multiple-choice questions paused the videos, with applause for correct answers and text explanations for incorrect ones, and responses were stored per user profile.

## Design Implications

### Context
#### Requirements
- Students accessed the game by registering with corporate email accounts using individual usernames and passwords
- Development required collaboration with a professional software company over approximately three months
#### Constraints
- The study used it as a six-hour supervised computer-laboratory intervention, not as a standalone replacement for laboratory practice

### Target Learners
- first-year undergraduate nursing students

### Learning Goals
- vital signs measurement skills: blood pressure, pulse, body temperature, respiratory rate

### Claims
- [3D Game Simulation No Achievement Difference Vital Signs](../claims/3d-game-simulation-no-achievement-difference-vital-signs.md) [+W]
- [Traditional Methods Higher Satisfaction Current Learning](../claims/traditional-methods-higher-satisfaction-current-learning.md) [-W]

## Patterns Used
- [Interactive Video Lecture](../patterns/interactive-video-lecture.md): Delivering the vital-signs measurement content as 3D-animated videos that pause for embedded multiple-choice questions, give immediate feedback (applause for correct, text explanations for incorrect), and follow up with a game module that applies what was learned

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch 3D videos** (instruct): no wiki element named. Watch 3D-animated videos that show how to measure vital signs.
2. **Answer embedded questions** (check): [Immediate Feedback](../elements/immediate-feedback.md). Answer multiple-choice questions that pause the video, earning applause or text explanations.
3. **Play the game** (reinforce): [Practice](../elements/practice.md). Play the game module to reinforce and apply the vital-signs skills just learned.

## Related Designs
- 

## Examples
-

## Key Sources
- Tanrıkulu F, Gündoğdu H, Erol F, Dikmen Y. (2025). A comparison of 3D game-based simulation versus traditional methods in vital signs education. BMC Medical Education. https://doi.org/10.1186/s12909-025-07980-4
