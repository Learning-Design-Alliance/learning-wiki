---
type: design
id: lia-onramp-tutorial-with-simulation
title: Research-based lock-in amplifier tutorial with an integrated LIA simulation, iteratively refined 18 times
description: A research-based OnRamp tutorial for the lock-in amplifier, built from professor interviews, a cognitive task analysis, and a LIA simulation that forms an integral part of the tutorial.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: devore-2013
    resource: "https://doi.org/10.1119/perc.2013.pr.018"
    title: "DeVore, S., Gauthier, A., Levy, J., & Singh, C. (2013). Improving Students' Understanding of Lock-In Amplifiers. 2013 PERC Proceedings. https://doi.org/10.1119/perc.2013.pr.018"
    author: "DeVore, S., Gauthier, A., Levy, J., & Singh, C"
---

# Research-based lock-in amplifier tutorial with an integrated LIA simulation, iteratively refined 18 times

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A research-based OnRamp tutorial for the lock-in amplifier, built from professor interviews, a cognitive task analysis, and a LIA simulation that forms an integral part of the tutorial. Most questions ask students to predict outputs from given input parameter sets, with hints, feedback, and both mathematical and conceptual explanations. The tutorial "was iteratively refined 18 times, based upon feedback from graduate students and professors".

## Design Implications

### Context
#### Requirements
- Development relied on interviews with physics faculty who use LIAs and a cognitive task analysis of the knowledge involved in operating a LIA.
#### Constraints
- Assessment reported in the article involved six physics graduate students; the pretest and posttest questions were matched for content but not identical.

### Target Learners
- physics graduate students beginning research using lock-in amplifiers

### Learning Goals
- purpose and function of the mixer and low-pass filter
- connecting conceptual and mathematical aspects of LIA operation

### Claims
- [Lia Tutorial Case1 Prepost Score Gain](../claims/lia-tutorial-case1-prepost-score-gain.md) [+M]
- [Lia Tutorial Case2 Prepost Score Gain](../claims/lia-tutorial-case2-prepost-score-gain.md) [+M]

## Patterns Used
- [Linked Multiple Representations](../patterns/linked-multiple-representations.md): its integrated LIA simulation serves as the concrete world view while questions make students predict outputs from input parameter sets and reconcile them with the tutorial's mathematical and conceptual explanations, linking representations to connect conceptual and mathematical aspects of LIA operation

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Predict outputs** (Commit to answers): [Prediction](../elements/prediction.md). Students predict LIA outputs from given input parameter sets before seeing explanations.
2. **Run the simulation** (Explore the system): [Simulation](../elements/simulation.md). Learners interact with the integrated LIA simulation that is an integral part of the tutorial.
3. **Get hints and feedback** (Correct and reinforce): [Provide Feedback](../elements/provide-feedback.md). Learners receive hints and feedback on their predictions as they work through the tutorial.
4. **Reconcile representations** (Refine understanding): no wiki element named. Students reconcile their predicted outputs with the tutorial's mathematical and conceptual explanations of LIA operation.
5. **Pre/post assessment** (Measure learning): [Assess performance](../elements/assess-performance.md). Learners' progress is measured with matched pretest and posttest questions.

## Related Designs
- 

## Examples
-

## Key Sources
- DeVore, S., Gauthier, A., Levy, J., & Singh, C. (2013). Improving Students' Understanding of Lock-In Amplifiers. 2013 PERC Proceedings. https://doi.org/10.1119/perc.2013.pr.018
