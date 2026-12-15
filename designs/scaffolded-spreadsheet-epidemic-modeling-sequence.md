---
type: design
id: scaffolded-spreadsheet-epidemic-modeling-sequence
title: Scaffolded guided-inquiry sequence in which epidemiological models are built one parameter at a time in spreadsheets
description: "The article's curriculum is a guided-inquiry active-learning case study in which students start from the simplest unlimited growth model and systematically modify it into finite population, SIR and SIRV forms, fitting..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: nelson-2021
    resource: "https://scholar.google.com/scholar?q=Introductory+models+of+COVID-19+in+the+United+States"
    title: "Nelson, P. H. (2021). Introductory models of COVID-19 in the United States. Department of Physics, Fisk University. https://scholar.google.com/scholar?q=Introductory+models+of+COVID-19+in+the+United+States"
    author: Nelson, P. H
---

# Scaffolded guided-inquiry sequence in which epidemiological models are built one parameter at a time in spreadsheets

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article's curriculum is a guided-inquiry active-learning case study in which students start from the simplest unlimited growth model and systematically modify it into finite population, SIR and SIRV forms, fitting each to US cases-per-day data. The teaching materials use "a scaffolded approach that focuses on the impact of each model parameter in a step-by-step manner", so each new parameter's implications can be investigated systematically.

## Design Implications

### Context
#### Requirements
- Students add a new parameter only when the data call for it: "students are only asked to add additional model parameters if the data call for them (Occam's Razor)."
#### Constraints
- The step-by-step approach is motivated because epidemiological models inherently produce exponential growth or decay in the infection rate, and in analogous kinetic models too many parameters led to fitted parameters of questionable physical significance.

### Target Learners
- undergraduate students in a biophysics/physiological modeling curriculum

### Learning Goals
- apply finite difference methods to epidemiological models
- apply systematic model development techniques to a complex real-world problem
- use non-linear least-squares methods to test model predictions against published data

### Claims
- [Students Discover Ug Exponential Growth Covid](../claims/students-discover-ug-exponential-growth-covid.md) [+M]
- Sirv Predicts Unfitted Holiday Data [+M]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): students construct increasingly complex epidemiological models in spreadsheets, test each against US cases-per-day data via least-squares fitting, and revise the model by adding parameters only when data discrepancies call for them

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Start simple** (baseline): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Begin from the simplest unlimited growth model.
2. **Build one parameter at a time** (scaffold): [Scaffolded Inquiry](../elements/scaffolded-inquiry.md). Modify the model step-by-step, focusing on each new parameter's impact.
3. **Fit to case data** (fit): [Data Analysis](../elements/data-analysis.md). Fit each model version to US cases-per-day data.
4. **Test predictions** (evaluate): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Check model predictions against published data using non-linear least-squares.
5. **Revise only when data demand** (revise): [Model Revision](../elements/model-revision.md). Add a new parameter only when data discrepancies call for it.
6. **Escalate model complexity** (extend): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Progress into finite population, SIR and SIRV forms.

## Principles Applied
- [Inquiry-based Learning](../principles/inquiry-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Nelson, P. H. (2021). Introductory models of COVID-19 in the United States. Department of Physics, Fisk University. https://scholar.google.com/scholar?q=Introductory+models+of+COVID-19+in+the+United+States. [doi:10.35459/tbp.2021.000200](https://doi.org/10.35459/tbp.2021.000200)
