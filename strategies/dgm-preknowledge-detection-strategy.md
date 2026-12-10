---
type: strategy
id: dgm-preknowledge-detection-strategy
title: Use the DGM to flag examinees with pre-knowledge on exposed items in testing programs
description: This strategy applies the DGM in real testing data to flag examinees whose performance suggests preknowledge of exposed items.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: zhan-shu-2013
    resource: "https://doi.org/10.1007/s11336-012-9311-3"
    title: "Zhan Shu, Robert Henson and Richard Luecht. (2013). Using Deterministic, Gated Item Response Theory Model to Detect Test Cheating due to Item Compromise. Psychometrika, Volume 78, Issue 3. https://doi.org/10.1007/s11336-012-9311-3"
    author: Zhan Shu, Robert Henson and Richard Luecht
---

# Use the DGM to flag examinees with pre-knowledge on exposed items in testing programs

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 theoretical), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
This strategy applies the DGM in real testing data to flag examinees whose performance suggests preknowledge of exposed items. The abstract states the model "can be used to identify examinees having pre-knowledge on the exposed items", with cheaters defined by significant score gain due to item exposure/compromise. Implementation relies on conditioning on item status and hierarchical MCMC estimation.

## Design Implications

### Context
#### Requirements
- Item status must be classified as exposed or unexposed so the model can condition on it
- Hierarchical Markov Chain Monte Carlo estimation must be performed
#### Constraints
- The abstract presents the use case as an illustration in a real data set

### Target Learners
- examinees in educational and credentialing tests

### Target Learning Goals
- detecting preknowledge of compromised test items

### Affordances
- [Deterministic Gated Irt Model Dgm](../research-methods/deterministic-gated-item-response-theory-model-dgm.md)

## Claims

- [DGM is proposed to identify cheaters with significant score gain due to item exposure/compromise by conditioning on item status](../claims/dgm-conditions-on-item-status.md) [+W]
- [Applied to a real data set, the DGM illustrates identifying examinees having pre-knowledge on the exposed items](../claims/dgm-real-data-preknowledge-illustration.md) [+W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Zhan Shu, Robert Henson and Richard Luecht. (2013). Using Deterministic, Gated Item Response Theory Model to Detect Test Cheating due to Item Compromise. Psychometrika, Volume 78, Issue 3. https://doi.org/10.1007/s11336-012-9311-3
