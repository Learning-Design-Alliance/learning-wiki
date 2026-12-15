---
type: design
id: bella-adventure-game-context
title: "BELLA adventure game context: math problems emerge naturally from a 3D sandbox role-playing game rather than as isolated exercises"
description: "BELLA embeds all math problems in an engaging adventure game in which Elle's spacecraft has crash-landed and she faces challenges requiring mathematical help."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-28
sources:
  - id: lenat-2014
    resource: "https://doi.org/10.1007/s40593-014-0016-x"
    title: "Lenat, D. B., & Durlach, P. J. (2014). Reinforcing Math Knowledge by Immersing Students in a Simulated Learning-By-Teaching Experience. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-014-0016-x"
    author: "Lenat, D. B., & Durlach, P. J"
---

# BELLA adventure game context: math problems emerge naturally from a 3D sandbox role-playing game rather than as isolated exercises

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
BELLA embeds all math problems in an engaging adventure game in which Elle's spacecraft has crash-landed and she faces challenges requiring mathematical help. The article emphasizes that "we have worked hard to make all the math problems emerge naturally in the course of that adventure, rather than being disembodied, isolated game show questions." For example, adding mixed numbers arises because Elle needs to find the shortest route on a map. Users who guess or bypass problems see consequences over time in wasted resources.

## Design Implications

### Context
#### Requirements
- Game, UI and Cyc run as separate components (Unity 3D, Firefox, Java) that communicate
#### Constraints
- An earlier storyline (shopping, cooking, construction) was rejected by students, who wanted futuristic sci-fi, robots, and aliens

### Target Learners
- Sixth-grade mathematics students

### Learning Goals
- Applying pre-algebra skills to situated problem-solving scenarios

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Crash-landing setup** (immerse): [Problem Scenario](../elements/problem-scenario.md). Learners enter the adventure in which Elle's crashed spacecraft creates challenges that require mathematical help.
2. **Situated problem emergence** (situate): no wiki element named. Math problems arise naturally from the adventure's challenges instead of appearing as isolated exercises.
3. **In-context problem solving** (apply): [Application of Knowledge](../elements/application-of-knowledge.md). Learners apply pre-algebra skills to the challenge at hand, such as adding mixed numbers to find the shortest route.
4. **Consequences of bypassing** (feedback): [Provide Feedback](../elements/provide-feedback.md). Guessing or bypassing problems shows up over time as wasted resources in the game world.

## Related Designs
- Bella Simulated Lbt Architecture

## Examples
-

## Key Sources
- Lenat, D. B., & Durlach, P. J. (2014). Reinforcing Math Knowledge by Immersing Students in a Simulated Learning-By-Teaching Experience. Int J Artif Intell Educ. https://doi.org/10.1007/s40593-014-0016-x
