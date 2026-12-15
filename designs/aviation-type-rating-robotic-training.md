---
type: design
id: aviation-type-rating-robotic-training
title: Aviation type-rating model as a framework for multi-platform robotic surgical training and credentialing
description: The article draws an analogy between robotic surgical training and aviation credentialling across different aircraft, described as type rating.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: larkins-kirsten-m-2022
    resource: "https://doi.org/10.1007/s11701-022-01475-w"
    title: "Larkins Kirsten M., Mohan Helen M., Gray Matthew, Costello Daniel M., Costello Anthony J., Heriot Alexander G., Warrier Satish K. (2022). Transferability of robotic console skills by early robotic surgeons: a multi-platform crossover trial of simulation training. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-022-01475-w"
    author: Larkins Kirsten M., Mohan Helen M., Gray Matthew, Costello Daniel M., Costello Anthony J., Heriot Alexander G., Warrier Satish K
---

# Aviation type-rating model as a framework for multi-platform robotic surgical training and credentialing

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article draws an analogy between robotic surgical training and aviation credentialling across different aircraft, described as type rating. In aviation, type rating is "an approved and standardised course of training which upon successful completion; the pilot is qualified to fly a particular type of aircraft", involving simulator exercises, recurrent training, line checks and maintenance of recency to avoid skills fade. Manufacturers design aircraft for similarity to allow cross-licensing, and the article suggests robotic platforms may similarly be cross-credentialed when risk metrics show they are not dissimilar enough to cause harm.

## Design Implications

### Context
#### Requirements
- Standardised training courses per platform type
- Recurrent training and recency requirements to prevent skills fade
- Assessment of platform similarity based on operation feel, console similarities and critical risk management
#### Constraints
- Robotic surgical training standards have not yet reached the example set in the aviation industry
- The decision-making behind cross-licensing similar aircraft is complex and only analogous

### Target Learners
- early robotic surgeons training across multiple robotic operating platforms

### Learning Goals
- safe and proficient console operation across multiple robotic platforms

### Claims
- [Risk Safety Metrics Equivalent](../claims/risk-safety-metrics-equivalent.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Type-rating course** (train): [Simulation](../elements/simulation.md). Complete an approved, standardised course of training for one robotic platform type, including simulator exercises.
2. **Line check** (qualify): [Performance-Based Assessment](../elements/performance-based-assessment.md). Pass line checks so that successful completion qualifies the surgeon on that platform.
3. **Recency maintenance** (sustain): no wiki element named. Complete recurrent training and meet recency requirements to prevent skills fade.
4. **Cross-credentialing** (extend): no wiki element named. Qualify on further robotic platforms when risk metrics show they are not dissimilar enough to cause harm.

## Principles Applied
- [Analogical Reasoning](../principles/analogical-reasoning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Larkins Kirsten M., Mohan Helen M., Gray Matthew, Costello Daniel M., Costello Anthony J., Heriot Alexander G., Warrier Satish K. (2022). Transferability of robotic console skills by early robotic surgeons: a multi-platform crossover trial of simulation training. Journal of Robotic Surgery. https://doi.org/10.1007/s11701-022-01475-w
