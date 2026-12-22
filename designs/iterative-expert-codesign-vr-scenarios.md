---
type: design
id: iterative-expert-codesign-vr-scenarios
title: Three-step iterative co-design of VR training scenarios with domain experts
description: "The article's scenario development followed a three-step iterative process: an expert from the firefighting domain sketched ideas and layouts, the sketches were translated into 3D environments using Unity3D, SketchUp..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: mossel-2021
    resource: "https://doi.org/10.1007/s10055-020-00487-x"
    title: "Mossel, A., Schoenauer, C., Froeschl, M., Peer, A., Goellner, J., Kaufmann, H. (2021). Immersive training of first responder squad leaders in untethered virtual reality. Virtual Reality. https://doi.org/10.1007/s10055-020-00487-x"
    author: Mossel, A., Schoenauer, C., Froeschl, M., Peer, A., Goellner, J., Kaufmann, H
---

# Three-step iterative co-design of VR training scenarios with domain experts

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's scenario development followed a three-step iterative process: an expert from the firefighting domain sketched ideas and layouts, the sketches were translated into 3D environments using Unity3D, SketchUp and Blender for rapid prototyping, and the scenarios were incrementally tested in VR labs with expert meetings feeding early feedback back into design. Quantitative evaluation during implementation also drove polygon reduction via billboards, skyboxes and low-polygon models to ensure high update rates.

## Design Implications

### Context
#### Requirements
- Close collaboration with domain experts experienced in command and training of fire brigades
- Iterative quantitative and qualitative evaluation of technical functionality and performance
#### Constraints
- Scenarios were aligned with the handbook for basic training of firefighters and mimic typical disaster sites at a medium amount of complexity, sufficient for realistic squad training simulation

### Target Learners
- on-site squad leaders of fire brigades

### Learning Goals
- realistic squad training simulation of disaster site assessment and command giving

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Expert sketching** (ideate): no wiki element named. An expert from the firefighting domain sketches ideas and layouts for the scenarios.
2. **3D translation** (prototype): [Prototyping](../elements/prototyping.md). Sketches are translated into 3D environments using Unity3D, SketchUp and Blender for rapid prototyping.
3. **VR lab testing** (test): [Simulation](../elements/simulation.md). Scenarios are incrementally tested in VR labs while expert meetings feed early feedback back into design.
4. **Performance tuning** (optimize): no wiki element named. Quantitative evaluation during implementation drives polygon reduction via billboards, skyboxes and low-polygon models to ensure high update rates.

## Related Designs
- 

## Examples
-

## Key Sources
- Mossel, A., Schoenauer, C., Froeschl, M., Peer, A., Goellner, J., Kaufmann, H. (2021). Immersive training of first responder squad leaders in untethered virtual reality. Virtual Reality. https://doi.org/10.1007/s10055-020-00487-x
