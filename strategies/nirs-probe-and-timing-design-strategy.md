---
type: strategy
id: nirs-probe-and-timing-design-strategy
title: "Match NIRS probe design and stimulus timing to the experiment's demands"
description: The review offers design guidance linking probe construction and paradigm timing to data quality.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-02
sources:
  - id: huppert-2009
    resource: "https://doi.org/10.1364/ao.48.00d280"
    title: "Huppert, T. J., Diamond, S. G., Franceschini, M. A., & Boas, D. A. (2009). HomER: a review of time-series analysis methods for near-infrared spectroscopy of the brain. Appl Opt. https://doi.org/10.1364/ao.48.00d280"
    author: "Huppert, T. J., Diamond, S. G., Franceschini, M. A., & Boas, D. A"
---

# Match NIRS probe design and stimulus timing to the experiment's demands

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
The review offers design guidance linking probe construction and paradigm timing to data quality. The authors state, "In general, we recommend that the probe design match the experiment": probes for moving subjects should be more rigid and secure, while quick setup matters for imaging children. On timing, they note stimulus events should be widely spaced or optimally jittered to reduce collinearity in the design matrix, and that event-related hemodynamic responses may be approximated by linear summation "provided that the interstimulus interval is longer than around 4 s."

## Design Implications

### Context
#### Requirements
- Anticipating planned filtering and deconvolution methods during experimental design
#### Constraints
- The article states improper stimulus timing can introduce numerical instabilities or underdetermination of the deconvolution equations, and long-duration stimulation is suboptimal for hypotheses about response-transient timing

### Target Learners
- NIRS experimenters designing paradigms, including studies with children or moving subjects

### Target Learning Goals
- Obtaining analyzable functional NIRS data with minimal experimental error and well-conditioned deconvolution

## Related Strategies

- [Anchor optical fibers away from the head (e.g., to a backpack or harness) to reduce NIRS motion artifacts](fiber-anchoring-reduce-nirs-motion-artifacts.md)

## Examples
-

## Key Sources
- Huppert, T. J., Diamond, S. G., Franceschini, M. A., & Boas, D. A. (2009). HomER: a review of time-series analysis methods for near-infrared spectroscopy of the brain. Appl Opt. https://doi.org/10.1364/ao.48.00d280
