---
type: strategy
id: real-time-concentration-notification-strategy
title: Notify instructors in real time when many learners are not concentrated so they can adjust content style and instructional strategy
description: "The article's design recommendation: the concentration detection system monitors learners' eye metrics during a class session and, when more than a threshold number of learners are classified as not concentrated, send..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-22
sources:
  - id: daniel-2017
    resource: "https://doi.org/10.4236/jcc.2017.54001"
    title: "Daniel, K.N. and Kamioka, E. (2017) Detection of Learner's Concentration in Distance Learning System with Multiple Biological Information. Journal of Computer and Communications, 5, 1-15. https://doi.org/10.4236/jcc.2017.54001"
    author: Daniel, K.N. and Kamioka, E
---

# Notify instructors in real time when many learners are not concentrated so they can adjust content style and instructional strategy

> **Strategy** · [All strategies](index.md)
> **Evidence** · 5 claims (5 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
The article's design recommendation: the concentration detection system monitors learners' eye metrics during a class session and, when more than a threshold number of learners are classified as not concentrated, sends a real-time notification to the instructor's computer display. The instructor can then "immediately adjust the content style and instructional strategy to the learners", which the authors state "will enhance the learners' concentration and make the session more interesting".

## Design Implications

### Context
#### Requirements
- A working concentration detection system with eye tracking and machine learning classification
- A threshold number of non-concentrated learners triggering the alert
- An LMS notification channel to the instructor's display
#### Constraints
- The real-time feedback mechanism had not been implemented or tested in this study; the authors state it as future work, and the system has not yet been tested in a real distance learning environment

### Target Learners
- distance learning instructors and their remote higher-education students

### Target Learning Goals
- maintaining learner concentration during live remote lectures
- adaptive adjustment of lecture delivery

## Claims

- [Multilayer Perceptron classifies learners' concentration from four eye metrics with 90.7% accuracy, outperforming SMO and J48](../claims/mlp-eye-metrics-concentration-90-7-accuracy.md) [+W]
- [Individual eye metrics show hypothesized group-level differences between easy and boring content but large per-subject deviation, so threshold-based discrimination fails and machine learning is required](../claims/eye-metric-deviation-threshold-fails-machine-learning.md) [+W]
- [Fixation duration is the most important eye metric: excluding it drops MLP accuracy from 90.7% to 66.7%](../claims/fixation-duration-most-important-eye-metric.md) [+W]
- [All four eye metrics are needed: excluding any single metric drops MLP accuracy below 80%](../claims/four-eye-metrics-jointly-needed-for-accuracy.md) [+W]
- [Learners prefer content combining pictures/figures with text; text-only content makes them bored and lose concentration easily](../claims/content-style-preference-figures-plus-text.md) [+W]

## Related Strategies

- [Embed the eye-tracking reading-ability model in online learning systems to route learners to materials by aptitude](embed-reading-model-in-online-systems.md)
- [Notify test proctors when students disengage so students give their best effort on testing day](notify-proctors-when-students-disengage.md)
- [Complement distributed peripheral information with aggregated display or multimodal notification](complement-peripheral-info-aggregated-multimodal.md)
- [Use two-way communication feedback from online meetings to adjust lecture speed, teaching strategy, and course material, as instructors do in classrooms](tele-instruction-feedback-driven-course-adjustment.md)

## Examples
-

## Key Sources
- Daniel, K.N. and Kamioka, E. (2017) Detection of Learner's Concentration in Distance Learning System with Multiple Biological Information. Journal of Computer and Communications, 5, 1-15. https://doi.org/10.4236/jcc.2017.54001
