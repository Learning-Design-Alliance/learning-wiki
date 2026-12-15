---
type: design
id: damped-pendulum-secret-objectives-experiment
title: Damped pendulum experiment with hidden Coulomb damping as a concrete secret-objectives implementation
description: A simple pendulum with a paper cone on the bob is presented as a worked example of embedding secret objectives.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: paul-a-bartlett-2019
    resource: "https://arxiv.org/abs/1905.07267"
    title: "Paul A. Bartlett, K. Dunnett. (2019). Secret objectives: promoting inquiry and tackling preconceptions in teaching laboratories. https://arxiv.org/abs/1905.07267"
    author: Paul A. Bartlett, K. Dunnett
---

# Damped pendulum experiment with hidden Coulomb damping as a concrete secret-objectives implementation

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A simple pendulum with a paper cone on the bob is presented as a worked example of embedding secret objectives. The script omits damping sources: attaching the string with 'a messy knot at the attachment to the pivot' introduces dry (Coulomb) damping producing linear amplitude decay, while students may expect only the exponential decay of viscous damping, confronting preconceptions when data disagree with the expected model.

## Design Implications

### Context
#### Requirements
- Little, if any, specialised equipment beyond that available in even high-school science departments
- A means of securing the string at the pivot so that friction can be introduced or removed
#### Constraints
- Students with strong preconceptions may ignore unexpected results or attempt to adjust measurement data to fit expectations

### Target Learners
- introductory undergraduate physics students

### Learning Goals
- identifying dominant damping mechanisms
- testing the limits of theoretical models
- observation during experiments

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Expect viscous decay** (Activate expectation): [Prediction](../elements/prediction.md). Students bring the expectation that the pendulum's amplitude decays exponentially, as viscous damping predicts.
2. **Run the pendulum** (Experiment): [Experimentation](../elements/experimentation.md). Students experiment with a simple pendulum whose string is secretly secured with a friction-introducing knot at the pivot.
3. **Observe the decay data** (Analyze data): [Data Analysis](../elements/data-analysis.md). Students observe and analyze the amplitude data, which shows linear rather than exponential decay.
4. **Hit the discrepancy** (Confront): [Discrepant Events](../elements/discrepant-events.md). Students confront their preconceptions when the observed data disagree with the damping model they expected.
5. **Identify the mechanism** (Revise model): no wiki element named. Students revise their model to identify the dominant damping mechanism and test the limits of the theoretical model.

## Related Designs
- 

## Examples
-

## Key Sources
- Paul A. Bartlett, K. Dunnett. (2019). Secret objectives: promoting inquiry and tackling preconceptions in teaching laboratories. https://arxiv.org/abs/1905.07267
