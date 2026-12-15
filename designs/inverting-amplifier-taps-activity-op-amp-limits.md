---
type: design
id: inverting-amplifier-taps-activity-op-amp-limits
title: Inverting amplifier TAPS interview activity on op-amp functional limits
description: "A hands-on think-aloud problem-solving activity built around \"an inverting ampliﬁer circuit (LF356 op-amp) operating outside its recommended voltage and frequency range at a gain of 10.\" The circuit was preset so the..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: laura-ríos-2019
    resource: "https://arxiv.org/abs/1901.02423"
    title: "Laura Ríos, Benjamin Pollard, Dimitri R. Dounas-Frazer, and H. J. Lewandowski. (2019). Using think-aloud interviews to characterize model-based reasoning in electronics for a laboratory course assessment. arXiv. https://arxiv.org/abs/1901.02423"
    author: Laura Ríos, Benjamin Pollard, Dimitri R. Dounas-Frazer, and H. J. Lewandowski
---

# Inverting amplifier TAPS interview activity on op-amp functional limits

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A hands-on think-aloud problem-solving activity built around "an inverting ampliﬁer circuit (LF356 op-amp) operating outside its recommended voltage and frequency range at a gain of 10." The circuit was preset so the output signal was clipped by the power rails and slightly distorted by the slew rate limit, while remaining recognizable. Students received a circuit diagram, the op-amp data sheet, and the gain equation, and were asked to make the circuit function as predicted, with an optional harder second activity at gain 100. The design deliberately allowed multiple pathways to resolving the issue.

## Design Implications

### Context
#### Requirements
- The activity was designed such that there were multiple pathways to resolving the issue, to elicit a large range of modeling behavior.
#### Constraints
- The activity targeted measurement/test apparatus errors (slew rate, bandwidth, clipping) rather than circuit construction errors, to explore a different error space than prior troubleshooting work.

### Target Learners
- junior and senior physics and engineering physics majors who had taken the electronics lab course

### Learning Goals
- reasoning about the functional limits of operational amplifiers
- model and apparatus revision to reconcile discrepancies

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Task setup** (present problem): [Problem Scenario](../elements/problem-scenario.md). Receive the circuit diagram, the op-amp data sheet, and the gain equation, and take up the task of making the circuit function as predicted.
2. **Discrepant output** (provoke conflict): [Cognitive Conflict](../elements/cognitive-conflict.md). Run the preset circuit and encounter an output clipped by the power rails and slightly distorted by the slew rate limit instead of functioning as predicted.
3. **Think-aloud debugging** (explore): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Investigate the fault hands-on and talk through their reasoning along whatever pathway they choose toward making the circuit function as predicted.
4. **Reconcile the discrepancy** (revise): [Model Revision](../elements/model-revision.md). Revise their model of the op-amp's functional limits and of the apparatus to reconcile the observed clipping and distortion.
5. **Harder second activity** (extend): no wiki element named. Optionally repeat the resolution task on the harder version of the circuit at gain 100.

## Related Designs
- 

## Examples
-

## Key Sources
- Laura Ríos, Benjamin Pollard, Dimitri R. Dounas-Frazer, and H. J. Lewandowski. (2019). Using think-aloud interviews to characterize model-based reasoning in electronics for a laboratory course assessment. arXiv. https://arxiv.org/abs/1901.02423
