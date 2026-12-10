---
type: strategy
id: model-guided-spaced-protocol-design
title: Use computational models of memory-related biochemical cascades to simulate and select optimized, possibly irregular, training protocols
description: "The review recommends replacing trial-and-error selection of training intervals with model-based design: build differential-equation models of the signalling cascades underlying plasticity, simulate many candidate pro..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-04
sources:
  - id: paul-smolen-2016
    resource: "https://doi.org/10.1038/nrn.2015.18"
    title: "Paul Smolen, Yili Zhang, John H Byrne. (2016). The right time to learn: mechanisms and optimization of spaced learning. Nat Rev Neurosci. https://doi.org/10.1038/nrn.2015.18"
    author: Paul Smolen, Yili Zhang, John H Byrne
---

# Use computational models of memory-related biochemical cascades to simulate and select optimized, possibly irregular, training protocols

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 review), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The review recommends replacing trial-and-error selection of training intervals with model-based design: build differential-equation models of the signalling cascades underlying plasticity, simulate many candidate protocols quickly, and empirically validate the predicted best protocols, which may have irregular intervals. The review states: "One approach is to develop models of the biochemical cascades that underlie memory formation and use simulations to rapidly test the effectiveness of different training protocols." This strategy was instantiated in Aplysia, where a simulated 'enhanced' protocol outperformed the standard protocol, and extended to rescue protocols restoring LTF under CBP or CREB1 knockdown.

## Design Implications

### Context
#### Requirements
- Knowledge of the dynamics of the signalling pathways underlying LTP and long-term memory, and empirical validation of model predictions
#### Constraints
- The review notes future models will remain incomplete owing to gaps in knowledge and uncertainties in biochemical parameter values, and that most current protocols are probably not optimal

### Target Learners
- learners whose training protocols can be experimentally controlled, from animal models to human education settings

### Target Learning Goals
- optimizing inter-trial interval structure for long-term memory formation and rescuing impaired plasticity

## Claims

- [A 60-minute training interval, but not 20 or 120 minutes, enhances object recognition learning in wild-type and fragile X model mice](../claims/mice-60-minute-interval-object-recognition.md) [+W]

## Related Strategies

- [Use validated computational models of spacing to predict forgetting and tailor the content and timing of training for individual learners](model-based-tailored-training-scheduling.md)

## Examples
-

## Key Sources
- Paul Smolen, Yili Zhang, John H Byrne. (2016). The right time to learn: mechanisms and optimization of spaced learning. Nat Rev Neurosci. https://doi.org/10.1038/nrn.2015.18
