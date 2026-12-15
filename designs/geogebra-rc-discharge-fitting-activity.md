---
type: design
id: geogebra-rc-discharge-fitting-activity
title: GeoGebra-based RC capacitor discharge fitting activity
description: A laboratory activity in which the discharge curve of a capacitor in an RC circuit driven by a square wave generator is displayed on an analog oscilloscope, photographed with a smartphone, and imported into GeoGebra.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: vera-montalbano-and-mauro-sirigu-2014
    resource: "https://www.geogebra.org"
    title: "Vera Montalbano and Mauro Sirigu. (2014). Seeing How Fitting Process Works. University of Siena, Italy. https://www.geogebra.org"
    author: Vera Montalbano and Mauro Sirigu
---

# GeoGebra-based RC capacitor discharge fitting activity

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A laboratory activity in which the discharge curve of a capacitor in an RC circuit driven by a square wave generator is displayed on an analog oscilloscope, photographed with a smartphone, and imported into GeoGebra. Students sample the curve by clicking points, superimpose an analytically defined exponential with a slider-defined time constant, estimate uncertainty with upper and lower envelope curves, and compare their manual fit with the automatic exponential regression (RegExp). The article reports it was designed during data analysis in a physics lab didactics course for pre-service teachers and is intended to be tested with high-school students.

## Design Implications

### Context
#### Requirements
- Low-budget instruments: square wave generator, RC circuit with ceramic capacitor, analog oscilloscope, smartphone, and GeoGebra; at least a sample of 10 measures of potential as a function of time
#### Constraints
- The article states the analysis of electric circuits is not the most effective moment to introduce fitting, since students meet electricity late and exponentials are not the best entry curve

### Target Learners
- secondary-school physics students
- pre-service physics teachers

### Learning Goals
- estimating the RC time constant
- understanding fitting and uncertainty
- applying analytic geometry to a physical problem

### Claims
- Geogebra Manual Fitting Time Constant Rc Circuit [+M]
- Slider Envelope Uncertainty Estimation [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Display the discharge curve** (experiment): [Experimentation](../elements/experimentation.md). Drive the RC circuit with a square wave generator and display the capacitor discharge curve on an analog oscilloscope.
2. **Digitize the curve** (capture): no wiki element named. Photograph the oscilloscope screen with a smartphone and import the image into GeoGebra.
3. **Sample the curve** (collect data): [Data Analysis](../elements/data-analysis.md). Sample the curve by clicking points, taking at least 10 measures of potential as a function of time.
4. **Manual exponential fit** (fit model): [Model Revision](../elements/model-revision.md). Superimpose an analytically defined exponential and adjust its slider-defined time constant to match the sampled points.
5. **Estimate uncertainty** (bound uncertainty): [Data Analysis](../elements/data-analysis.md). Estimate the fit's uncertainty with upper and lower envelope curves.
6. **Compare with automatic regression** (check fit): [Comparing Cases](../elements/comparing-cases.md). Compare the manual fit with the automatic exponential regression (RegExp).

## Related Designs
- 

## Examples
-

## Key Sources
- Vera Montalbano and Mauro Sirigu. (2014). Seeing How Fitting Process Works. University of Siena, Italy. https://www.geogebra.org
