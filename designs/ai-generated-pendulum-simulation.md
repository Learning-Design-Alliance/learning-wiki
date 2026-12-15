---
type: design
id: ai-generated-pendulum-simulation
title: Simple pendulum simulation with parameter sliders, analytical-overlay graph, and enhanced large-angle version
description: An LLM-generated interactive pendulum simulation (Figure 1) with sliders for mass, length, initial angle, and angular velocity, and graphs of angle and angular velocity over time with the analytical small-angle soluti...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: yossi-ben-zion-2024
    resource: "https://arxiv.org/abs/2412.07482"
    title: "Yossi Ben-Zion, Roi Einhorn Zarzecki, Joshua Glazer, Noah D. Finkelstein. (2024). Leveraging AI for Rapid Generation of Physics Simulations in Education: Building Your Own Virtual Lab. https://arxiv.org/abs/2412.07482"
    author: Yossi Ben-Zion, Roi Einhorn Zarzecki, Joshua Glazer, Noah D. Finkelstein
---

# Simple pendulum simulation with parameter sliders, analytical-overlay graph, and enhanced large-angle version

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
An LLM-generated interactive pendulum simulation (Figure 1) with sliders for mass, length, initial angle, and angular velocity, and graphs of angle and angular velocity over time with the analytical small-angle solution overlaid. An enhanced version (Figure 2) adds "full rotations and non-periodic trajectories", a friction slider demonstrating damping, pendulum tension over time, and energy distribution bars. Generated with OpenAI's O1 or Claude 3.5 Sonnet.

## Design Implications

### Context
#### Requirements
- Numerical solution via Runge-Kutta methods; real-time slider updates; graph reset on parameter change
#### Constraints
- The small-angle analytical overlay diverges from the numerical solution at larger initial angles, illustrating the limits of the approximation

### Target Learners
- physics students studying harmonic motion
- educators teaching classical mechanics

### Learning Goals
- exploring how length affects period
- understanding limits of the small-angle approximation
- observing damping and energy distribution

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Adjust parameters** (configure): [Simulation](../elements/simulation.md). Set mass, length, initial angle, and angular velocity with sliders.
2. **Observe the motion** (observe): [Simulation](../elements/simulation.md). Watch angle and angular velocity over time as graphs reset on each parameter change.
3. **Compare with theory** (compare): [Comparing Cases](../elements/comparing-cases.md). See where the small-angle analytical overlay diverges from the numerical solution at larger initial angles.
4. **Explore large angles** (explore): [Simulation](../elements/simulation.md). Use the enhanced version to see full rotations and non-periodic trajectories.
5. **Demonstrate damping** (demonstrate): [Simulation](../elements/simulation.md). Move the friction slider to show damping.
6. **Track energy** (interpret): [Data Analysis](../elements/data-analysis.md). Watch pendulum tension over time and energy distribution bars.

## Related Designs

- [Three pedagogical design considerations for physics simulations: consistent world view, multiple representations, and game for concept testing](three-pedagogical-simulation-design-considerations.md)

## Examples
-

## Key Sources
- Yossi Ben-Zion, Roi Einhorn Zarzecki, Joshua Glazer, Noah D. Finkelstein. (2024). Leveraging AI for Rapid Generation of Physics Simulations in Education: Building Your Own Virtual Lab. https://arxiv.org/abs/2412.07482
