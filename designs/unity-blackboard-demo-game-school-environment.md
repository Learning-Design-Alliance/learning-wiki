---
type: design
id: unity-blackboard-demo-game-school-environment
title: Demo game rendering Blackboard course elements as 3D school environments
description: A standalone Universal Windows Platform demo game serving as the practical use case for the integration package.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: araz-yusubov-2026
    resource: "https://github.com/ADA-SITE-SITE4890-2023-Spring/senior-design-project-ay5-gamification-2-0-unity-bb/"
    title: "Araz Yusubov, Tangiz Alizada, Michael Bechtel. (2026). Hypergamigication Through Integrating Game Engines and Learning Management Systems: Ender's Game. https://github.com/ADA-SITE-SITE4890-2023-Spring/senior-design-project-ay5-gamification-2-0-unity-bb/"
    author: Araz Yusubov, Tangiz Alizada, Michael Bechtel
---

# Demo game rendering Blackboard course elements as 3D school environments

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A standalone Universal Windows Platform demo game serving as the practical use case for the integration package. After logging in through the Blackboard page, students see portals for each course leading to a classroom scene with a board displaying announcements, assignments, and grades, and cabinets for weekly material folders. The paper describes that "There is a row of tall cabinets under the big board, each representing a weekly materials folder" and that clicking a material downloads it automatically.

## Design Implications

### Context
#### Requirements
- The Unity integration package and authorized access to the student's Blackboard courses
#### Constraints
- Built for UWP, which the authors call a legacy framework; WebGL is identified as most suitable for full bidirectional hypergamification

### Target Learners
- higher education students

### Learning Goals
- accessing course announcements, assignments, grades, and materials within a game environment

### Claims


## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Log in via Blackboard** (authenticate): [Learning Management Systems](../elements/learning-management-systems.md). Log in through the Blackboard page to enter the 3D school game.
2. **Enter a course portal** (navigate): no wiki element named. Enter the portal for one of their courses to reach its classroom scene.
3. **Read the classroom board** (check updates): [Learning Management Systems](../elements/learning-management-systems.md). View announcements, assignments, and grades displayed on the big board.
4. **Open weekly material cabinets** (fetch materials): [Learning Management Systems](../elements/learning-management-systems.md). Open a cabinet for a weekly materials folder and click a material to download it automatically.

## Related Designs

- [Hypergamification: bidirectional LMS-game integration where the whole game environment is generated from LMS content](hypergamification-bidirectional-lms-game-integration.md)

## Examples

- [Reusable Unity package for Blackboard Learn API integration](../products/reusable-unity-package-for-blackboard-learn-api-integration.md): the reusable Unity package that handles Blackboard authentication and Learn API calls

## Key Sources
- Araz Yusubov, Tangiz Alizada, Michael Bechtel. (2026). Hypergamigication Through Integrating Game Engines and Learning Management Systems: Ender's Game. https://github.com/ADA-SITE-SITE4890-2023-Spring/senior-design-project-ay5-gamification-2-0-unity-bb/
