---
type: design
id: coffee-filter-terminal-velocity-model-comparison-lab
title: Coffee-filter terminal-velocity lab activity for comparing linear and drag models
description: "A mechanics lab activity in which \"students drop stacks of coffee filters, use a position sensor to identify regions in which the stacks travel at terminal velocity, and then evaluate whether the terminal velocity is..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-18
sources:
  - id: ng-holmes-and-emily-m-smith-2014
    resource: "http://cperl.lassp.cornell.edu/content/learning-objectives-intro-physics-lab-courses-cornell-university"
    title: "N.G. Holmes and Emily M. Smith. (2014). Operationalizing the AAPT Learning Goals for the Lab. http://cperl.lassp.cornell.edu/content/learning-objectives-intro-physics-lab-courses-cornell-university"
    author: N.G. Holmes and Emily M. Smith
---

# Coffee-filter terminal-velocity lab activity for comparing linear and drag models

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A mechanics lab activity in which "students drop stacks of coffee filters, use a position sensor to identify regions in which the stacks travel at terminal velocity, and then evaluate whether the terminal velocity is linear or quadratic with the mass of the stack." Students decide what range of position-versus-time data is sufficiently linear and quantify their uncertainty, then use fitting tools from an invention task to compare the two possible models by chi-squared. The two models look very similar if the uncertainty is too large or the range of masses is too small, so students must improve their experiment.

## Design Implications

### Context
#### Requirements
- Students must decide what 'sufficient' or 'reasonable' means, with feedback from the instructor
- The two models must look similar under large uncertainty or a small range of masses to require iteration
#### Constraints
- The activity is offered as a demonstration of the operationalization of the goals, not a coherent description of the course transformation; it builds from activities already carried out in traditional labs to save costs

### Target Learners
- students in first-semester, calculus-based introductory mechanics

### Learning Goals
- identify, minimize and/or quantify sources of statistical uncertainty
- decide what and how much data are gathered to produce reliable measurements
- plot a residual graph and calculate the chi-squared statistic to compare data to a model
- design, carry out, and improve an experiment to test competing physical models

### Claims

- [In the classroom activity, students extended the parabolic motion model with a velocity-dependent drag force to accurately predict a kicked soccer ball's trajectory](../claims/soccer-ball-drag-computational-extension.md) [+W]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): testing competing linear and quadratic drag models against collected coffee-filter data—comparing fits via residuals and chi-squared and iteratively revising the apparatus/procedure until the models can be distinguished, with students also extending a motion model with drag to predict a soccer ball trajectory

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Drop filter stacks** (collect data): [Experimentation](../elements/experimentation.md). Drop stacks of coffee filters and use a position sensor to locate the regions where the stacks travel at terminal velocity.
2. **Judge the data** (select data): [Data Analysis](../elements/data-analysis.md). Decide what range of position-versus-time data is sufficiently linear, with instructor feedback, and quantify the statistical uncertainty.
3. **Compare the two models** (test models): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Use the fitting tools from an invention task to compare the linear and quadratic terminal-velocity models by chi-squared.
4. **Improve the experiment** (iterate): [Experimentation](../elements/experimentation.md). When large uncertainty or too small a range of masses makes the models look alike, revise the apparatus and procedure until they can be distinguished.
5. **Extend the model** (apply): [Model Revision](../elements/model-revision.md). Extend a motion model with a velocity-dependent drag force to predict a kicked soccer ball's trajectory.

## Related Designs

- [Air-resistance tutorial problem with greater-than-terminal-velocity throw and explicit coordinate system](air-resistance-terminal-velocity-sign-problem.md)

## Examples
-

## Key Sources
- N.G. Holmes and Emily M. Smith. (2014). Operationalizing the AAPT Learning Goals for the Lab. http://cperl.lassp.cornell.edu/content/learning-objectives-intro-physics-lab-courses-cornell-university
