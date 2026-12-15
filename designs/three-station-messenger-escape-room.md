---
type: design
id: three-station-messenger-escape-room
title: Three-station messenger-structured escape room with coordinate-reveal narrative
description: The escape room is organized as three interactive stations, each focused on one cosmic messenger and its detection method, embedded in an immersive astrophysical narrative.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: e-prandini-2025
    resource: "https://arxiv.org/abs/2509.14190"
    title: "E. Prandini, S. Hemmer, I. Viale, M. Branca, L. Campagnoni, G. Cataldi, M. Circella, J.-P. Jonckheere, E. Leonora and G. Silvestri. (2025). SkyNET-scape Room: An Escape Room to Explore Astroparticle Physics. 39th International Cosmic Ray Conference (ICRC2025). https://arxiv.org/abs/2509.14190"
    author: E. Prandini, S. Hemmer, I. Viale, M. Branca, L. Campagnoni, G. Cataldi, M. Circella, J.-P. Jonckheere, E. Leonora and G. Silvestri
---

# Three-station messenger-structured escape room with coordinate-reveal narrative

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The escape room is organized as three interactive stations, each focused on one cosmic messenger and its detection method, embedded in an immersive astrophysical narrative. Completing each station's challenges reveals part of the celestial coordinates, and the full coordinates let participants identify the event's location in the planetarium software Stellarium, giving the experience what the authors call "a scientifically meaningful outcome." Stations map to real experiments: Pierre Auger Observatory for cosmic rays, MAGIC/CTAO for gamma rays, and KM3NeT for neutrinos.

## Design Implications

### Context
#### Requirements
- Each station features three challenges, at least one involving experimental or hands-on reasoning
#### Constraints
- Activity hosted within a single physical room arranged to support the modular station layout

### Target Learners
- general public
- secondary-school students

### Learning Goals
- understanding cosmic messengers and their detection techniques
- cooperation and teamwork

### Claims
- 

## Patterns Used
- [Educational Escape Room](../patterns/educational-escape-room.md): Runs the whole astrophysics session as a narrative-framed, team-based escape room: an immersive mission story sets up three stations of content puzzles on cosmic messengers, whose solved challenges yield coordinate clues that act as the lock check culminating in locating the event in Stellarium

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Narrative immersion** (immerse): [Mission-Based Learning](../elements/mission-based-learning.md). Enter the escape room framed by an immersive astrophysical narrative with the goal of identifying the event.
2. **Cosmic-ray station** (solve): [Experimentation](../elements/experimentation.md). Complete the Pierre Auger station's three challenges, at least one hands-on, to reveal part of the celestial coordinates.
3. **Gamma-ray station** (solve): [Experimentation](../elements/experimentation.md). Complete the MAGIC/CTAO station's challenges to reveal the next part of the coordinates.
4. **Neutrino station** (solve): [Experimentation](../elements/experimentation.md). Complete the KM3NeT station's challenges to reveal the final part of the coordinates.
5. **Stellarium reveal** (apply): [Simulation](../elements/simulation.md). Combine the full coordinates to identify the event's location in the planetarium software.

## Related Designs
- [Skynet Scape Room Escape Room](skynet-scape-room-escape-room.md)

## Examples
-

## Key Sources
- E. Prandini, S. Hemmer, I. Viale, M. Branca, L. Campagnoni, G. Cataldi, M. Circella, J.-P. Jonckheere, E. Leonora and G. Silvestri. (2025). SkyNET-scape Room: An Escape Room to Explore Astroparticle Physics. 39th International Cosmic Ray Conference (ICRC2025). https://arxiv.org/abs/2509.14190
