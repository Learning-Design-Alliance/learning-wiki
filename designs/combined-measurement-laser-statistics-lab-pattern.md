---
type: design
id: combined-measurement-laser-statistics-lab-pattern
title: Laboratory combining a fundamental-constant measurement, laser physics investigation, and nontrivial statistical analysis
description: "The article's laboratory design integrates three strands in one experiment: an accurate measurement of a fundamental constant, investigation of the basic laser system's longitudinal modes, and nontrivial statistical a..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
sources:
  - id: daniel-j-dorazio-2010
    resource: "https://arxiv.org/abs/1006.5462"
    title: "Daniel J. D'Orazio, Mark Pearson, Justin T. Schultz, Daniel Sidor, Michael Best, Kenneth Goodfellow, Robert E. Scholten, and James D. White. (2010). Measuring the speed of light using beating longitudinal modes in an open-cavity HeNe laser. https://arxiv.org/abs/1006.5462"
    author: "Daniel J. D'Orazio, Mark Pearson, Justin T. Schultz, Daniel Sidor, Michael Best, Kenneth Goodfellow, Robert E. Scholten, and James D. White"
---

# Laboratory combining a fundamental-constant measurement, laser physics investigation, and nontrivial statistical analysis

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's laboratory design integrates three strands in one experiment: an accurate measurement of a fundamental constant, investigation of the basic laser system's longitudinal modes, and nontrivial statistical analysis. The authors state the experiment "exposes students to a variety of experimental and mathematical techniques, demonstrates the importance of uncertainty in measurement, provides a meaningful context for using weighted regression". The weighted regression is motivated by data-dependent uncertainties in both variables, giving students an authentic reason for the technique.

## Design Implications

### Context
#### Requirements
- Apparatus that produces data with non-uniform, data-dependent uncertainties so that weighted least squares regression has a genuine purpose
#### Constraints
- Improvements such as a precision linear stage or laser locking to hold mode amplitudes constant would be beyond the necessary scope of an intermediate physics laboratory course, per the authors

### Target Learners
- undergraduate physics students in an advanced laboratory course

### Target Goals
- experimental technique
- uncertainty in measurement
- weighted regression
- familiarity with lasers, Fabry-Perot interferometers, and RF spectrum analyzers

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Experimental measurement** (measure & investigate): [Experimentation](../elements/experimentation.md). Measure a fundamental constant and investigate the laser's longitudinal modes using the open-cavity HeNe apparatus, Fabry-Perot interferometer, and RF spectrum analyzer.
2. **Weighted regression analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Analyze the collected data with weighted least squares regression, motivated by data-dependent uncertainties in both variables.

## Related Designs

- [Upper-level laboratory course design combining small enrollment, extended lab time, precision experiments, a self-paced Python curve-fitting module, and grade weight on uncertainty skills](phys359-uncertainty-course-design-pattern.md)

## Related Patterns

- [Combining visual demonstrations, guided inquiry, computational-model manipulation, and group discussion to teach cutting-edge science concepts](demo-inquiry-model-discussion-sequence.md)
- [Adjustable open-cavity HeNe laser apparatus](../elements/adjustable-open-cavity-hene-laser-apparatus.md) — the apparatus the experiment uses

## Examples

- [Extend the curriculum with student-built interferometer projects and a Bayesian parameter-estimation unit](../strategies/future-extensions-interferometer-and-bayesian-unit.md)

## Key Sources
- Daniel J. D'Orazio, Mark Pearson, Justin T. Schultz, Daniel Sidor, Michael Best, Kenneth Goodfellow, Robert E. Scholten, and James D. White. (2010). Measuring the speed of light using beating longitudinal modes in an open-cavity HeNe laser. https://arxiv.org/abs/1006.5462
