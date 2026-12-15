---
type: design
id: quantitative-comparison-tools-decision-tree
title: Quantitative comparison tool set with decision tree (t′-score, weighted χ2, residual plots)
description: "The experimental curriculum taught a set of analysis tools \"used regularly by scientists in any field\": the t′-score index comparing two measured values with uncertainty (the difference over the uncertainty in the dif..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: ng-holmes-2015
    resource: "https://doi.org/10.1073/pnas.1505329112"
    title: "N.G. Holmes, Carl E. Wieman, D.A. Bonn. (2015). Teaching critical thinking. Proceedings of the National Academy of Sciences. https://doi.org/10.1073/pnas.1505329112"
    author: N.G. Holmes, Carl E. Wieman, D.A. Bonn
---

# Quantitative comparison tool set with decision tree (t′-score, weighted χ2, residual plots)

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The experimental curriculum taught a set of analysis tools "used regularly by scientists in any field": the t′-score index comparing two measured values with uncertainty (the difference over the uncertainty in the difference), weighted χ2 for least-squares fitting of data to models, and residual plots showing the point-by-point difference between measured data and a model. Each tool was paired with a decision tree for interpreting outcomes and choosing follow-up actions, such as improving precision when uncertainties may be overestimated or identifying systematic errors when the model appears limited. Procedural tools (histograms, mean, standard deviation, uncertainty propagation) were taught to both conditions.

## Design Implications

### Context
#### Requirements
- Students must be taught both the comparison tools and a framework for using them to decide how to act on comparisons
#### Constraints
- A large χ2 might reflect an issue with the model, but students were deliberately not told what to do about it, leaving room for autonomous decision making

### Target Learners
- first-year undergraduate physics lab students

### Learning Goals
- quantitative comparison of measurements and models
- interpreting disagreement in units of uncertainty

### Claims
- [Comparison Cycle Framework Critical Thinking](comparison-cycle-framework-critical-thinking.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Quantitative comparison** (quantify disagreement): [Data Analysis](../elements/data-analysis.md). Compute t′-score, weighted χ2, and residual plots to compare measured values against models in units of uncertainty.
2. **Decision-tree interpretation** (interpret and decide): [Decision-Making](../elements/decision-making.md). Read each comparison outcome through the tool's paired decision tree and autonomously choose how to act on it.
3. **Follow-up action** (act autonomously): no wiki element named. Pursue the chosen follow-up, such as improving precision or identifying systematic errors, without being told the answer.

## Related Designs

- [Model-comparison lab activities require linearly related variables, competing models, simple data collection, and messy data](activity-design-for-model-comparison-labs.md)

## Examples
-

## Key Sources
- N.G. Holmes, Carl E. Wieman, D.A. Bonn. (2015). Teaching critical thinking. Proceedings of the National Academy of Sciences. https://doi.org/10.1073/pnas.1505329112
