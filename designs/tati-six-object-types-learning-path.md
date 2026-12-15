---
type: design
id: tati-six-object-types-learning-path
title: "A sequence of six object types realizing Papert's learning path into Newtonian laws of motion"
description: "TATI offers six object types — NOROBJECT, GEOOBJECT, VELOBJECT, ACCOBJECT, NEWOBJECT and PHYOBJECT — corresponding to Papert's proposed sequence of geometry, speed, acceleration and Newtonian turtles plus the two basi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: dos-santos-2012
    resource: "http://www.tatilogo.com/"
    title: "dos Santos, R. P. (2012). TATI - A Logo-like Interface for Microworlds and Simulations for Physics Teaching in Second Life. http://www.tatilogo.com/"
    author: dos Santos, R. P
---

# A sequence of six object types realizing Papert's learning path into Newtonian laws of motion

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
TATI offers six object types — NOROBJECT, GEOOBJECT, VELOBJECT, ACCOBJECT, NEWOBJECT and PHYOBJECT — corresponding to Papert's proposed sequence of geometry, speed, acceleration and Newtonian turtles plus the two basic Second Life object kinds. Each type accepts only a restricted command set (e.g. ACCOBJECTs "accepts only the command SETACCEL"), so each populates a microworld with its own physical laws. The authors believe this sequence "accomplishes his learning path (Ibid., p. 123) proposal, helping to alleviate students' difficulty in discriminating between the concepts of position, velocity and acceleration".

## Design Implications

### Context
#### Requirements
- Objects of each type must accept only commands appropriate to their physical state variables, so that position cannot be set directly on velocity, acceleration or Newtonian objects
#### Constraints
- The four turtle-type objects required carefully coded LSL scripts that superseded the standard SL object properties

### Target Learners
- Physics students learning Newtonian mechanics

### Learning Goals
- Progressing from Aristotelian ideas through Newton's Laws along a learning path
- Discriminating position, velocity and acceleration

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Geometry microworld** (explore position): [Simulation](../elements/simulation.md). Command GEOOBJECTs in a microworld whose restricted command set makes geometric movement the only law, grounding the position concept first.
2. **Velocity microworld** (differentiate velocity): [Simulation](../elements/simulation.md). Move up to VELOBJECTs so velocity can be commanded and observed as a state variable distinct from position.
3. **Acceleration microworld** (isolate acceleration): [Simulation](../elements/simulation.md). Drive ACCOBJECTs that accept only SETACCEL, making acceleration the sole lever in their microworld's laws.
4. **Newtonian microworld** (integrate laws): [Simulation](../elements/simulation.md). Graduate to NEWOBJECTs obeying Newton's laws, combining position, velocity and acceleration in one microworld.

## Principles Applied
- [Sequencing](../principles/sequencing.md)

## Related Designs
- Tati Second Life Physics Microworld Interface

## Examples
-

## Key Sources
- dos Santos, R. P. (2012). TATI - A Logo-like Interface for Microworlds and Simulations for Physics Teaching in Second Life. http://www.tatilogo.com/
