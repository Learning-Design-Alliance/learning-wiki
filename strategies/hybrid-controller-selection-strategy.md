---
type: strategy
id: hybrid-controller-selection-strategy
title: Selectively implement as physical controllers only the tools whose interactions a standard VR controller cannot represent, and integrate the rest into the standard controller
description: The article recommends targeting development effort at appropriate combinations of real tools and standard VR controllers rather than building every tool physically.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: seunggon-jeon-2021
    resource: "https://doi.org/10.3390/s21217193"
    title: "Seunggon Jeon, Seungwon Paik, Ungyeon Yang, Patrick C. Shih, and Kyungsik Han. (2021). The More, the Better? Improving VR Firefighting Training System with Realistic Firefighter Tools as Controllers. Sensors 2021, 21(21), 7193. https://doi.org/10.3390/s21217193"
    author: Seunggon Jeon, Seungwon Paik, Ungyeon Yang, Patrick C. Shih, and Kyungsik Han
---

# Selectively implement as physical controllers only the tools whose interactions a standard VR controller cannot represent, and integrate the rest into the standard controller

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The article recommends targeting development effort at appropriate combinations of real tools and standard VR controllers rather than building every tool physically. In its hybrid condition, "we kept the real fire hose and used the standard VR controller to simulate the use of fire axe, flashlight, and air pressure gauge," because the hose requires a joint-rotation twist the standard controller cannot physically represent. The authors argue this is more cost-effective, since the hybrid condition was as effective as using multiple real tools while real tool development requires significant time, cost, and effort.

## Design Implications

### Context
#### Requirements
- identify the desired training goal and analyze which tool interactions exceed the standard controller's physical affordances before choosing which tools to build
#### Constraints
- the fire hose choice is only one of various possible hybrid combinations; user experience may vary depending on different combinations of tools and standard VR controllers

### Target Learners
- VR training developers and novice trainees in field-based simulations

### Target Learning Goals
- optimizing perceived presence and cognitive load in VR training
- reducing development cost and overhead

## Claims

- [Using four real firefighting tools produces significantly higher overall cognitive load than both the hybrid condition and two standard VR controllers](../claims/four-real-tools-higher-cognitive-load.md) [+M]
- [In VR firefighting training, a hybrid condition (one real tool plus one standard VR controller) yields higher overall perceived presence than two standard VR controllers, comparable to four real tools](../claims/hybrid-vr-controller-higher-presence.md) [+M]
- [Having more realistic VR control devices does not necessarily guarantee a higher level of user experience](../claims/more-realism-not-guarantee-better-ux.md) [+M]
- [A pilot study found that using multiple real tools in VR induces high cognitive load because users must learn, transport, and replace the tools](../claims/pilot-multiple-tools-cognitive-load.md) [+W]

## Related Strategies

- [Adapt VR controller modality to trainee expertise: standard controllers for novices, real tools for experienced trainees](controller-modality-by-expertise.md)

## Examples
-

## Key Sources
- Seunggon Jeon, Seungwon Paik, Ungyeon Yang, Patrick C. Shih, and Kyungsik Han. (2021). The More, the Better? Improving VR Firefighting Training System with Realistic Firefighter Tools as Controllers. Sensors 2021, 21(21), 7193. https://doi.org/10.3390/s21217193
