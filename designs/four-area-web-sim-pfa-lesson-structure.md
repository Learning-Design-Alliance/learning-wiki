---
type: design
id: four-area-web-sim-pfa-lesson-structure
title: "Four-area web-based simulation lesson structure: pre-learning, pre-briefing, simulation, debriefing"
description: "The program structures online simulation learning into four phases: pre-learning (earthquake and PFA content), pre-briefing (scenario introduction, participation instructions, client information, and five learning goa..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: choi-2024
    resource: "https://doi.org/10.1155/2024/8806047"
    title: "Choi, E.-J., & Choi, Y.-J. (2024). Development and Effect of an Interactive Simulated Education Program for Psychological First Aid: A Randomized Controlled Trial. Journal of Nursing Management. https://doi.org/10.1155/2024/8806047"
    author: "Choi, E.-J., & Choi, Y.-J"
---

# Four-area web-based simulation lesson structure: pre-learning, pre-briefing, simulation, debriefing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The program structures online simulation learning into four phases: pre-learning (earthquake and PFA content), pre-briefing (scenario introduction, participation instructions, client information, and five learning goals), simulation (12 video clips and 11 quiz games), and debriefing (self-debriefing written via a menu screen). This mirrors the experiential learning emphasis the article draws from Kolb, in which "learning is a continuous process that combines experience, cognition, perception, and action".

## Design Implications

### Context
#### Requirements
- Scenario and quiz content grounded in literature review, needs assessment, and consultation with experts and disaster victims, as done in the development phase.
#### Constraints
- Disaster situations are "difficult to fully reproduce through traditional methods such as role-play or simulation education", so fidelity is bounded by web-based video and quiz formats.

### Target Learners
- nurses

### Learning Goals
- disaster psychological support skills
- problem-solving in disaster scenarios

### Claims

- [The developed web-based PFA program passed expert and user usability evaluations before trial deployment](../claims/web-pfa-program-usability-evaluation.md) [+W]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): Structuring the web-based PFA lesson as a pre-briefing phase (scenario introduction, participation instructions, learning goals), then an immersive simulation phase (video clips and quiz games), then a closing debriefing phase (self-debriefing), adapted to a self-paced online setting

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-learning** (Prepare): no wiki element named. Learners study earthquake and PFA content before the simulation.
2. **Pre-briefing** (Orient): [Problem Scenario](../elements/problem-scenario.md). Learners are introduced to the scenario, participation instructions, client information, and the five learning goals.
3. **Simulation** (Enact): [Simulation](../elements/simulation.md). Learners work through 12 video clips and 11 quiz games in the disaster scenario.
4. **Debriefing** (Reflect): [Debrief](../elements/debrief.md). Learners write a self-debriefing via a menu screen.

## Principles Applied
- [Experiential Learning](../principles/experiential-learning.md)

## Related Designs

- [A 4-hour, three-session PFA training program adapted from WHO guidelines with lecture, simulation, and role-playing](who-pfa-4h-three-session-training.md)
- [The briefing–scenario–debriefing (BSD) cycle as a design scaffold for distributing guidance, feedback, and representational work over time](bsd-cycle-design-scaffold.md)
- [Clinical Scenario Simulation Course (CSSC): a standardized Briefing–Facilitation–Debriefing simulation program for ANE management](cssc-briefing-facilitation-debriefing-model.md)
- [Clinical-scenario simulation practice with web-based preview and teacher-guided debriefing](sbme-clinical-scenario-practice-pattern.md)
- [Five-scenario first-person environmental VR game with experiential learning design](five-scenario-first-person-environmental-vr-game.md)

## Examples
-

## Key Sources
- Choi, E.-J., & Choi, Y.-J. (2024). Development and Effect of an Interactive Simulated Education Program for Psychological First Aid: A Randomized Controlled Trial. Journal of Nursing Management. https://doi.org/10.1155/2024/8806047
