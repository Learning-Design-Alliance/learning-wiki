---
type: design
id: t-prime-comparison-framework
title: "The t' framework: comparing measurements against their combined uncertainty to guide iterative lab improvement"
description: "The t' paradigm is the article's organizing framework for physics lab measurement."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: david-marasco-foothill-college-2022
    resource: "https://www.calculator.net/z-score-calculator.html"
    title: "David Marasco (Foothill College). (2022). Balancing broomsticks to a t! https://www.calculator.net/z-score-calculator.html"
    author: David Marasco (Foothill College)
---

# The t' framework: comparing measurements against their combined uncertainty to guide iterative lab improvement

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The t' paradigm is the article's organizing framework for physics lab measurement. As the article explains, "Results of measurements are compared to either theoretical predictions or other sets of measurements, and the distance between the values is divided by their combined uncertainty," giving students "information about their measurements" and guiding next experimental steps. The framework supports a cycle of experiment critique and upgrade.

## Design Implications

### Context
#### Requirements
- Students must calculate means and standard errors for their data
- Measurements or a theoretical prediction to compare against
#### Constraints
- 

### Target Learners
- introductory physics lab students at a two-year college

### Learning Goals
- quantitative measurement comparison
- iterative experimental improvement

### Claims
- [T Prime Above Three Top Heavy Longer](../claims/t-prime-above-three-top-heavy-longer.md) [+M]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): running its lab-improvement cycle: students first produce their own measurement results, then juxtapose them with an external candidate (a theoretical prediction or another set of measurements), adjudicate agreement quantitatively via t', and use the verdict to critique and upgrade the experiment before re-running it

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Produce measurements** (produce results): [Experimentation](../elements/experimentation.md). Students run the lab and produce their own measurement results, calculating means and standard errors.
2. **Compare via t'** (adjudicate agreement): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Juxtapose results with a theoretical prediction or another set of measurements and divide the distance by their combined uncertainty.
3. **Critique and upgrade** (revise experiment): [Revision](../elements/revision.md). Use the t' verdict to critique and upgrade the experiment.
4. **Re-run experiment** (iterate cycle): [Experimentation](../elements/experimentation.md). Re-run the upgraded experiment to continue the lab-improvement cycle.

## Related Designs
- 

## Examples
-

## Key Sources
- David Marasco (Foothill College). (2022). Balancing broomsticks to a t! https://www.calculator.net/z-score-calculator.html
