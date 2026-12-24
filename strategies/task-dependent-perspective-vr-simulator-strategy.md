---
type: strategy
id: task-dependent-perspective-vr-simulator-strategy
title: "Match VR simulator perspective to the task: external views for undercarriage-style tasks, FPV retained for realism"
description: The article recommends selecting the simulator perspective according to the learning task rather than fixing one viewpoint.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: long-cheng-2026
    resource: "https://doi.org/10.1109/TVCG.2026.3679892"
    title: "Long Cheng, Gilberto Mazzola, Samuel Knüsel, Michael Schreiner, and Andreas Kunz. (2026). U-NEXT: A User–Centered New Prototype for Walking Excavator Simulator. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3679892"
    author: Long Cheng, Gilberto Mazzola, Samuel Knüsel, Michael Schreiner, and Andreas Kunz
---

# Match VR simulator perspective to the task: external views for undercarriage-style tasks, FPV retained for realism

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
The article recommends selecting the simulator perspective according to the learning task rather than fixing one viewpoint. For tasks requiring observation of the full machine pose, "providing an optional TPV or by augmenting FPV with a mixed perspective" is suggested; TPV alone is not recommended because of its lower perceived usefulness, while FPV preserves the immersion participants preferred.

## Design Implications

### Context
#### Requirements
- A VR simulator whose tasks differ in whether full-body/external pose visibility matters
- An HMD supporting multiple camera perspectives or hybrid overlay elements
#### Constraints
- Applies to cockpit-controlled robot operation learning with novice users; the authors note expert operators may adopt different strategies and benefit differently from the same viewpoints

### Target Learners
- Novice operators of walking excavators and similar cockpit-controlled robotic systems

### Target Learning Goals
- Machine operation skills requiring whole-body pose awareness and spatial planning

## Claims

- [Third-person view improved undercarriage learning performance in the VR walking excavator simulator](../claims/tpv-better-undercarriage-task-vr-simulator.md) [+M]
- [First-person view gave better uppercarriage performance than third-person view during VR practice, but not in the later test](../claims/fpv-better-uppercarriage-task-vr-simulator.md) [+M]
- [Users rated a mixed perspective (first-person view plus external display and miniature model) higher for control than either single view, though it was always tried last](../claims/mixed-perspective-highest-subjective-ratings.md) [+W]
- [Third-person view did not reduce motion sickness and was rated less useful overall than first-person view in a VR excavator simulator](../claims/tpv-no-sickness-reduction-lower-preference.md) [~M]

## Related Strategies
- 

## Examples
-

## Key Sources
- Long Cheng, Gilberto Mazzola, Samuel Knüsel, Michael Schreiner, and Andreas Kunz. (2026). U-NEXT: A User–Centered New Prototype for Walking Excavator Simulator. IEEE Transactions on Visualization and Computer Graphics. https://doi.org/10.1109/TVCG.2026.3679892
