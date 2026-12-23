---
type: strategy
id: web-simulation-before-physical-hardware-testing
title: Simulate hardware in an interactive web prototype to test with users before building the physical device
description: The article recommends creating a quick simulated device to gather user feedback before physical construction.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: palomares-jm-2026
    resource: "https://doi.org/10.2196/75744"
    title: "Palomares JM, Molina-Luque R, León-García F, Casares-Rodríguez I, García-Rodríguez M, Villena Esponera MP, Molina-Recio G. (2026). SMARTCLOTH Prototype for Dietary Management in Patients With Diabetes Mellitus: Tutorial on Human-Centered Design Methodology for Health Care Hardware Development. Journal of Medical Internet Research. https://doi.org/10.2196/75744"
    author: Palomares JM, Molina-Luque R, León-García F, Casares-Rodríguez I, García-Rodríguez M, Villena Esponera MP, Molina-Recio G
---

# Simulate hardware in an interactive web prototype to test with users before building the physical device

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article recommends creating a quick simulated device to gather user feedback before physical construction. It states: "we decide to include a quick and easy mechanism for creating a simulated device to ask users about the product without building it physically. This tool would reduce the costs of the overall design and development process." The SMARTCLOTH team implemented this as an interactive web prototype built with the Phaser 3 HTML5/JavaScript game framework, letting users test functionalities without the final product.

## Design Implications

### Context
#### Requirements
- A web-based interactive prototype that simulates the device's core behaviors
- A game-capable framework with fast rendering and multitouch input on mobile and desktop browsers
#### Constraints
- Several assumptions and simplifications had to be made; for example, human meal-preparation actions (cutting portions, using a plate or bowl) fell outside the scope of the simulated physical device

### Target Learners
- patients with diabetes

### Target Learning Goals
- weighing foods and estimating macronutrient portions

### Affordances
- [Double Diamond Health Hardware Tutorial](../designs/double-diamond-health-hardware-tutorial.md)

## Claims

- [Iterative usability testing of SMARTCLOTH web prototypes showed error rates and required guidance decreasing as prototypes evolved](../claims/smartcloth-errors-guidance-decreased-iterations.md) [+W]
- [Qualitative usability feedback highlighted clarity, motivational value, and educational potential, while older participants requested larger text and simplified controls, and motivational barriers persisted among low-adherence older adults](../claims/smartcloth-qualitative-usability-feedback.md) [+W]

## Related Strategies

- [Gather feedback from multiple trainee and expert user groups at each prototype iteration to drive simulator design improvements](iterative-multi-group-user-testing-simulator-design.md)
- [Product Testing](product-testing.md)

## Examples
-

## Key Sources
- Palomares JM, Molina-Luque R, León-García F, Casares-Rodríguez I, García-Rodríguez M, Villena Esponera MP, Molina-Recio G. (2026). SMARTCLOTH Prototype for Dietary Management in Patients With Diabetes Mellitus: Tutorial on Human-Centered Design Methodology for Health Care Hardware Development. Journal of Medical Internet Research. https://doi.org/10.2196/75744
