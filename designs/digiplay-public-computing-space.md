---
type: design
id: digiplay-public-computing-space
title: "DigiPlay: a public walk-up installation of open-source, glass-box multi-agent simulations"
description: "DigiPlay is a public learning environment in an indoor walkway at the University of Calgary, consisting of three 80\" touch screens displaying open-source simulations of complex systems programmed in Processing."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: pratim-sengupta-2017
    resource: "https://arxiv.org/abs/1702.04855"
    title: "Pratim Sengupta, Marie-Claire Shanahan. (2017). Open Science, Public Engagement and the University. https://arxiv.org/abs/1702.04855"
    author: Pratim Sengupta, Marie-Claire Shanahan
---

# DigiPlay: a public walk-up installation of open-source, glass-box multi-agent simulations

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
DigiPlay is a public learning environment in an indoor walkway at the University of Calgary, consisting of three 80" touch screens displaying open-source simulations of complex systems programmed in Processing. Visitors can modify emergent flocking patterns by adding boids via touch, or "make deeper changes to the way the individual boids interact by accessing the underlying code" by hitting the Escape key to reveal the code while simulations run. Posters explain the boid rules, and an on-site facilitator encourages visitors to hack the simulations.

## Design Implications

### Context
#### Requirements
- Open-source, glass-box simulation code; touch-sensitive screens; just-in-time on-screen instructions; posters explaining agent rules; an on-site facilitator with deep understanding of the underlying code
#### Constraints
- The current setup comprises simulations of complexity (flocking boids) designed in the Processing language

### Target Learners
- Walk-in public of all ages, from elementary-grade children to graduate students

### Learning Goals
- Understanding agent-level rules and emergent system-level behavior in complex systems

### Claims

- [Multi-agent simulations are chosen because agent-based models help learners ground emergent phenomena in embodied agent-level intuitions](../claims/agent-based-models-ground-emergence-in-agent-level-intuitions.md) [+W]
- [In a public computation space, visitors appropriate designers' code, producing figured worlds dissonant from the designers' intent](../claims/visitor-appropriation-of-code-dissonant-figured-worlds.md) [+W]
- [Open source code fragments function as boundary objects between designers' and visitors' figured worlds](../claims/code-as-boundary-object-designer-visitor-figured-worlds.md) [+W]
- [Public code play supports visitors' multi-level explanations of emergent patterns in agent-level terms](../claims/public-code-play-supports-agent-level-explanations.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Walk up to the screens** (orient): [Simulation](../elements/simulation.md). Visitors encounter open-source simulations of complex systems running on public touch screens.
2. **Read the boid rules** (explain): [Conceptual Overviews](../elements/conceptual-overviews.md). Posters explain the agent-level rules behind the emergent flocking patterns.
3. **Play by touch** (manipulate): [Simulation](../elements/simulation.md). Visitors modify emergent flocking patterns by adding boids via touch.
4. **Hack the code** (experiment): [Experimentation](../elements/experimentation.md). Encouraged by the on-site facilitator, visitors hit Escape to reveal the running code and make deeper changes to how boids interact.

## Related Designs

- [DigiPlay public computation environment with glass-box open-source multi-touch simulations](digiplay-public-computation-environment.md)

## Examples
-

## Key Sources
- Pratim Sengupta, Marie-Claire Shanahan. (2017). Open Science, Public Engagement and the University. https://arxiv.org/abs/1702.04855
