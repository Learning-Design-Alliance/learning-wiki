---
type: design
id: one-dimensional-polymer-segment-model-rubber-entropy
title: "One-dimensional polymer segment model linking configurational entropy to rubber's thermomechanics"
description: "The article's model treats a rubber polymer as a 1-D chain of fixed-length segments contributing ±a to the total length L."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: theodore-a-brzinski-iii-and-karen-e-daniels-2015
    resource: "https://arxiv.org/abs/1508.00538v1"
    title: "Theodore A. Brzinski III and Karen E. Daniels. (2015). Stretching Rubber, Stretching Minds: a polymer physics lab for teaching entropy. https://arxiv.org/abs/1508.00538v1"
    author: Theodore A. Brzinski III and Karen E. Daniels
---

# One-dimensional polymer segment model linking configurational entropy to rubber's thermomechanics

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's model treats a rubber polymer as a 1-D chain of fixed-length segments contributing ±a to the total length L. Counting configurations yields the configurational entropy, "a measure of the polymers' freedom of motion", which falls as stretching pulls polymers taut; combined with the First Law this gives tension increasing with temperature, and for small extensions "the tension is linear in L, like Hooke's law". Students use the same model to predict adiabatic temperature changes.

## Design Implications

### Context
#### Requirements
- Students derive the tension-temperature relation and complete the analytic prediction for the adiabatic temperature change before undertaking the lab activity.
#### Constraints
- The linear tension-extension prediction is derived only for small extensions, via the binomial expansion.
- The adiabatic temperature-change calculation assumes the temperature change is much smaller than the initial temperature.

### Target Learners
- second- and third-year undergraduate students in an advanced thermal physics course

### Learning Goals
- relate microscopic molecular configurations to macroscopic thermodynamic behavior
- apply the First Law of Thermodynamics and both microscopic and bulk definitions of entropy

### Claims
- Rubber Tension Relaxation Asymmetry Stretched Unstretched [+M]
- Exponential Cooling Fit Supports Tension Temperature Relation [+M]
- Adiabatic Tension Extension Nonlinear Deviation [~M]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): students build the explicit 1-D segment-chain model, derive the tension-temperature and adiabatic-cooling predictions analytically before the lab, then test them against rubber-tension and cooling measurements and evaluate agreement and the observed nonlinear deviation

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Build segment-chain model** (model building): [Concrete Modeling](../elements/concrete-modeling.md). Build the explicit 1-D segment-chain model of rubber as fixed-length segments contributing ±a to the total length L.
2. **Derive predictions** (analytic prediction): no wiki element named. Derive the tension-temperature relation and complete the analytic prediction for the adiabatic temperature change before the lab.
3. **Lab test** (empirical test): [Experimentation](../elements/experimentation.md). Test the analytic predictions against rubber-tension and cooling measurements in the lab activity.
4. **Evaluate fit** (evaluate agreement): [Data Analysis](../elements/data-analysis.md). Evaluate agreement between predictions and measurements and the observed nonlinear deviation.

## Related Designs

- [Adiabatic expansion model of the atmospheric temperature gradient, with stated scope limits](adiabatic-atmosphere-lapse-rate-model.md)

## Examples
-

## Key Sources
- Theodore A. Brzinski III and Karen E. Daniels. (2015). Stretching Rubber, Stretching Minds: a polymer physics lab for teaching entropy. https://arxiv.org/abs/1508.00538v1
