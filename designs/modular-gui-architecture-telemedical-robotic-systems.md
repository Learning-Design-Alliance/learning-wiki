---
type: design
id: modular-gui-architecture-telemedical-robotic-systems
title: Generalized modular GUI architecture for telemedical robotic systems
description: "A generalized GUI architecture that clusters all relevant information within core GUI areas using \"a modular panel layout, where interface areas can adapt in size and visibility depending on the clinical workﬂow\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: sven-kolb-2026
    resource: "https://doi.org/10.1007/s11548-026-03701-4"
    title: "Sven Kolb, Marie Kautt, Lars Wagner, Simon Saurbier, Sven Matthiesen, Dirk Wilhelm, Carolin Müller. (2026). User-centered design of graphical user interfaces for telemedical robotic systems: development and usability study. International Journal of Computer Assisted Radiology and Surgery. https://doi.org/10.1007/s11548-026-03701-4"
    author: Sven Kolb, Marie Kautt, Lars Wagner, Simon Saurbier, Sven Matthiesen, Dirk Wilhelm, Carolin Müller
---

# Generalized modular GUI architecture for telemedical robotic systems

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A generalized GUI architecture that clusters all relevant information within core GUI areas using "a modular panel layout, where interface areas can adapt in size and visibility depending on the clinical workﬂow". A unified left-hand navigation bar ensures consistency across scenarios and aligns with hospital information system design practices. During development of a new system, the layout can be adapted to application-specific requirements while retaining higher-level structures and interaction paradigms. The article instantiated it as a static Figma prototype and functional PyQt GUIs for telesonography (RUSS) and robotic tension pneumothorax assistance.

## Design Implications

### Context
#### Requirements
- Remote physicians remain in control of the telemedical workflow; the GUI must integrate multimodal sensing, imaging, and teleoperation functionalities.
#### Constraints
- Per-use-case adaptations occur (e.g., Control Panel II was repositioned for the tPTX use case following user feedback).

### Target Learners
- physicians using telemedical robotic systems

### Learning Goals
- safe, efficient, and intuitive interaction with telemedical robotic systems across diagnostic and interventional workflows

### Claims
- [Cross Scenario Learning Transfer Modular Gui](../claims/cross-scenario-learning-transfer-modular-gui.md) [+M]

## Related Designs
- 

## Examples
-

## Key Sources
- Sven Kolb, Marie Kautt, Lars Wagner, Simon Saurbier, Sven Matthiesen, Dirk Wilhelm, Carolin Müller. (2026). User-centered design of graphical user interfaces for telemedical robotic systems: development and usability study. International Journal of Computer Assisted Radiology and Surgery. https://doi.org/10.1007/s11548-026-03701-4
