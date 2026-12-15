---
type: design
id: game-centered-p5js-mechanics-exercise-set
title: A set of seven game-like p5.js programming activities for introductory mechanics, released on the PICUP site, with a p5.js-based learning management system
description: The article presents six required hour-long activities plus one optional extra-credit activity at OSU Marion — Planetoids, Lunar descent, Bellicose birds, Planetoids with momentum, with torque, with a spring, and Bell...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: orban-2017
    resource: "https://arxiv.org/abs/1701.01867"
    title: "Orban, C., Porter, C. D, Smith, J. R. H., and Brecht, N. K., Britt, C. A., Teeling-Smith, R. M., & Harper, K. A. (2017). A Game-Centered, Interactive Approach for Using Programming Exercises in Introductory Physics. https://arxiv.org/abs/1701.01867"
    author: "Orban, C., Porter, C. D, Smith, J. R. H., and Brecht, N. K., Britt, C. A., Teeling-Smith, R. M., & Harper, K. A"
---

# A set of seven game-like p5.js programming activities for introductory mechanics, released on the PICUP site, with a p5.js-based learning management system

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article presents six required hour-long activities plus one optional extra-credit activity at OSU Marion — Planetoids, Lunar descent, Bellicose birds, Planetoids with momentum, with torque, with a spring, and Bellicose birds with energy — which build on each other, share a vector color scheme matching the textbook, and contain optional challenges. The full set and code are available at http://compadre.org/PICUP. A companion website, "which can be thought of as a p5.js-based learning management system", lets teachers quickly view submissions and give feedback, and was used for the first time in spring 2017 at OSU Marion.

## Design Implications

### Context
#### Requirements
- A browser and the p5.js library; no installations or plugins, so no IT involvement is needed
- Exercises must be completed in sequence, since they build off each other in a way that makes starting in the middle hard
#### Constraints
- About 125 students from OSU's regional campus in Marion have completed the exercises; the energy exercise is more difficult than the others and very few students have completed it so far

### Target Learners
- absolute beginner programmers in algebra-based or calculus-based introductory physics at high school or college level

### Learning Goals
- iterative application of forces, momentum conservation, torque, harmonic motion, projectile trajectories, and energy conservation

### Claims
- [Planetoids Exercise Appropriate Difficulty Survey](../claims/planetoids-exercise-appropriate-difficulty-survey.md) [+M]
- Euler Cromer Energy Drift Trapezoidal Fix Exercise [+M]
- [Spring Exercise Period Amplitude Independence](../claims/spring-exercise-period-amplitude-independence.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Planetoids start** (launch): no wiki element named. Begin the sequence with the Planetoids game-like programming activity.
2. **Sequenced build-up** (progress): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Work through the exercises in order because each builds off the previous one.
3. **Optional challenges** (extend): no wiki element named. Take on the optional challenges embedded in the activities.
4. **Submit for feedback** (assess): [Submission](../elements/submission.md). Submit exercise work on the companion site where teachers view it and give feedback.
5. **Extra-credit energy** (enrich): no wiki element named. Optionally attempt the harder extra-credit energy exercise.

## Related Designs

- [Scaffolded open-ended computational final project assessed with a seven-dimension rubric](scaffolded-computational-final-project-rubric.md)

## Examples
-

## Key Sources
- Orban, C., Porter, C. D, Smith, J. R. H., and Brecht, N. K., Britt, C. A., Teeling-Smith, R. M., & Harper, K. A. (2017). A Game-Centered, Interactive Approach for Using Programming Exercises in Introductory Physics. https://arxiv.org/abs/1701.01867
