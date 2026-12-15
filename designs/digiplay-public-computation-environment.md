---
type: design
id: digiplay-public-computation-environment
title: DigiPlay public computation environment with glass-box open-source multi-touch simulations
description: DigiPlay is a public learning environment in an indoor walkway at the University of Calgary.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: pratim-sengupta-marie-claire-shanahan-2016
    title: "Pratim Sengupta & Marie-Claire Shanahan. (2016). STEM as Public Computation and Boundary Play. STEM2016, University of Calgary."
    author: "Pratim Sengupta & Marie-Claire Shanahan"
---

# DigiPlay public computation environment with glass-box open-source multi-touch simulations

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (5 for) · 2 studies (1 review, 1 qualitative), `q2` · 0 of 2 report an effect size · 5 claims rest on one study

## Description
DigiPlay is a public learning environment in an indoor walkway at the University of Calgary. As the authors describe it, "It consists of three 80" touch screens, each powered by  a desktop. The screens currently display open source simulations of complex systems" — multi-agent flocking simulations written in the Processing language, based on Reynolds' boids algorithm. Visitors add boids by touching the screens, can press Escape to open the live code in fullscreen visualization mode, read the boids' rules on glass-wall posters, receive just-in-time on-screen instructions, and interact with an on-site facilitator who is a member of the development team.

## Design Implications

### Context
#### Requirements
- Open source software designed for professional use, placed on large touch screens in a public walkway
- An on-site facilitator with deep understanding of the underlying code, plus posters and on-screen instructions explaining the agents' rules
#### Constraints
- It is housed within a university, so many observed visitors were likely affiliated with the university; visits were short, averaging 10-15 minutes

### Target Learners
- any member of the public walking into the space, including children and university-affiliated adults

### Learning Goals
- understanding emergence in complex systems
- direct engagement with open source scientific code

### Claims

- [Multi-agent simulations are chosen because agent-based models help learners ground emergent phenomena in embodied agent-level intuitions](../claims/agent-based-models-ground-emergence-in-agent-level-intuitions.md) [+W]
- [In a public computation space, visitors appropriate designers' code, producing figured worlds dissonant from the designers' intent](../claims/visitor-appropriation-of-code-dissonant-figured-worlds.md) [+W]
- [Open source code fragments function as boundary objects between designers' and visitors' figured worlds](../claims/code-as-boundary-object-designer-visitor-figured-worlds.md) [+W]
- [Public code play supports visitors' multi-level explanations of emergent patterns in agent-level terms](../claims/public-code-play-supports-agent-level-explanations.md) [+W]
- [Agent-based computing enables learners to build multi-level explanations of complex phenomena by connecting agent-level intuitions to emergent aggregate behaviors](../claims/agent-based-computing-connects-agent-intuitions-to-emergent-phenomena.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Walk in** (Orient): no wiki element named. Any member of the public enters the walkway and encounters the touch screens running open-source simulations.
2. **Play with the simulation** (Engage): [Simulation](../elements/simulation.md). Visitors intervene in the multi-agent flocking simulation by adding boids through touch.
3. **Read the rules** (Explain): [Conceptual Overviews](../elements/conceptual-overviews.md). Visitors read posters on the glass wall that explain the rules governing the boids.
4. **Get just-in-time support** (Guide): [Provide guidance](../elements/provide-guidance.md). On-screen instructions appear as needed and the on-site facilitator, a development team member, answers questions.
5. **Open the code** (Expose): no wiki element named. Visitors press Escape to reveal the live source code behind the simulation in fullscreen visualization mode.

## Related Designs

- [DigiPlay: a public walk-up installation of open-source, glass-box multi-agent simulations](digiplay-public-computing-space.md)

## Examples
-

## Key Sources
- Pratim Sengupta & Marie-Claire Shanahan. (2016). STEM as Public Computation and Boundary Play. STEM2016, University of Calgary.
