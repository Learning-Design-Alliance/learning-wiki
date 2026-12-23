---
type: design
id: tile-based-realtime-fire-spreading-logic
title: Real-time tile-based fire spreading logic enabling tool-fire interactivity
description: "To let trainees' tool actions affect fire behavior, the authors avoided physically accurate offline fire simulations and implemented \"a non-physically accurate, yet plausible, cell-based spreading logic\", designed wit..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: calandra-2022
    resource: "https://doi.org/10.1007/s10055-022-00704-9"
    title: "Calandra, D., De Lorenzis, F., Cannavò, A., & Lamberti, F. (2022). Immersive virtual reality and passive haptic interfaces to improve procedural learning in a formal training course for first responders. Virtual Reality. https://doi.org/10.1007/s10055-022-00704-9"
    author: "Calandra, D., De Lorenzis, F., Cannavò, A., & Lamberti, F"
---

# Real-time tile-based fire spreading logic enabling tool-fire interactivity

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
To let trainees' tool actions affect fire behavior, the authors avoided physically accurate offline fire simulations and implemented "a non-physically accurate, yet plausible, cell-based spreading logic", designed with experts from the firefighting unit. The terrain is covered by a grid of tiles whose maxFuel parameter is set by ray-casting against spawned fuel meshes; fire elements pass through Birth, Development, and Extinction states, and a higher-level logic spreads fire using fire speed, wind strength and direction, tile humidity, and remaining fuel. The rake removes fuel, the beater removes an oxygen parameter to extinguish fire (with excessive speed or force leaving oxygen unaffected and speeding spreading), and the shovel combines both behaviors.

## Design Implications

### Context
#### Requirements
- Fuel spawning (random or controlled with quantity, density, and type), configurable wind, and a Terrain Grid whose tile size is variable (25 cm x 25 cm by default)
#### Constraints
- The models are simplified versions of the mathematical models by Rothermel (1972), so the simulation is plausible rather than physically accurate

### Target Learners
- beginner volunteer forest firefighters

### Learning Goals
- understanding how tool use affects fire spread and extinguishment

### Claims
- 

## Related Designs
- Vrts Forest Firefighting Passive Haptics

## Examples
-

## Key Sources
- Calandra, D., De Lorenzis, F., Cannavò, A., & Lamberti, F. (2022). Immersive virtual reality and passive haptic interfaces to improve procedural learning in a formal training course for first responders. Virtual Reality. https://doi.org/10.1007/s10055-022-00704-9
