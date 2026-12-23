---
type: strategy
id: mixed-methods-sus-eye-tracking-triangulation-strategy
title: Combine subjective usability ratings with objective eye-tracking in a mixed-methods GUI evaluation
description: The article adopts a mixed-methods evaluation combining SUS, end-user-adapted heuristic questionnaires, and eye-tracking (dwell time, time to first fixation, fixation counts on workflow-specific AOIs).
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: sven-kolb-2026
    resource: "https://doi.org/10.1007/s11548-026-03701-4"
    title: "Sven Kolb, Marie Kautt, Lars Wagner, Simon Saurbier, Sven Matthiesen, Dirk Wilhelm, Carolin Müller. (2026). User-centered design of graphical user interfaces for telemedical robotic systems: development and usability study. International Journal of Computer Assisted Radiology and Surgery. https://doi.org/10.1007/s11548-026-03701-4"
    author: Sven Kolb, Marie Kautt, Lars Wagner, Simon Saurbier, Sven Matthiesen, Dirk Wilhelm, Carolin Müller
---

# Combine subjective usability ratings with objective eye-tracking in a mixed-methods GUI evaluation

> **Strategy** · [All strategies](index.md)
> **Evidence** · 4 claims (2 for, 2 mixed) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
The article adopts a mixed-methods evaluation combining SUS, end-user-adapted heuristic questionnaires, and eye-tracking (dwell time, time to first fixation, fixation counts on workflow-specific AOIs). The mixed-methods design "provided complementary insights via triangulation, helped to analyze outliers, and revealed additional design issues not captured by one method alone". Eye-tracking added behavioral evidence that increased confidence in questionnaire trends despite a small phase 2 sample.

## Design Implications

### Context
#### Requirements
- Controlled study environment with constant lighting and standardized calibration (three-point calibration before each session) to ensure comparability.
#### Constraints
- Eye-tracking was applied only in phase 2 because the static prototype did not allow meaningful interaction besides page switching.

### Target Learners
- physicians interacting with telemedical GUIs

### Target Learning Goals
- comprehensive evaluation of usability and user interaction with telemedical robotic systems

## Claims

- [Eye-tracking revealed that control-mode changes were not sufficiently communicated by the GUI status area or info label, a design issue not captured by SUS or heuristic ratings](../claims/eye-tracking-mode-change-communication-gap.md) [+W]
- [Physicians made slightly fewer fixations on a second run with telemedical GUIs after a short training session, with no significance test reported (n=9)](../claims/eye-tracking-repeated-exposure-training-effect.md) [+W]
- [SUS scores for the telesonography GUI were slightly higher for the static prototype than the functional implementation, with no significant difference between phases](../claims/telesonography-sus-slight-decrease-nonsignificant.md) [~W]
- [SUS scores for the tPTX telemedical GUI increased from the static-prototype phase to the functional phase, though the increase was not statistically significant](../claims/tptx-sus-scores-increase-nonsignificant.md) [~W]

## Related Strategies

- [Involve clinical end-users directly in heuristic evaluation by reformulating Nielsen's heuristics into a SUS-aligned questionnaire](end-user-adapted-heuristic-questionnaire-strategy.md)

## Examples
-

## Key Sources
- Sven Kolb, Marie Kautt, Lars Wagner, Simon Saurbier, Sven Matthiesen, Dirk Wilhelm, Carolin Müller. (2026). User-centered design of graphical user interfaces for telemedical robotic systems: development and usability study. International Journal of Computer Assisted Radiology and Surgery. https://doi.org/10.1007/s11548-026-03701-4
