---
type: design
id: virtual-lab-experiment-structure-pattern
title: "Consistent virtual lab structure: objective, theory, simulation procedure, pre-lab and post-lab questions, and data analysis tables"
description: "Every experiment in the manual follows the same reusable structure: an objective stating what is investigated, a theory and physical principles section with the relevant equations, an apparatus-and-procedure section b..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: neel-haldolaarachchige-and-kalani-hettiarachchilage-2020
    resource: "https://phet.colorado.edu/en/simulation/coulombs-law"
    title: "Neel Haldolaarachchige and Kalani Hettiarachchilage. (2020). Introductory E & M Lab Manual for Virtual Teaching. https://phet.colorado.edu/en/simulation/coulombs-law"
    author: Neel Haldolaarachchige and Kalani Hettiarachchilage
---

# Consistent virtual lab structure: objective, theory, simulation procedure, pre-lab and post-lab questions, and data analysis tables

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Every experiment in the manual follows the same reusable structure: an objective stating what is investigated, a theory and physical principles section with the relevant equations, an apparatus-and-procedure section built around a named simulation with step-by-step instructions, pre-lab questions, post-lab questions, and data analysis and calculations tables with percent-difference comparisons. For example, Experiment 1 asks students to "Compare observed and calculated coulomb force between charged objects by calculating percent difference." This consistent scaffold supports students working independently in a virtual setting.

## Design Implications

### Context
#### Requirements
- Access to the assigned OER simulation for each experiment; lab report submission
#### Constraints
- Grain size: lesson-level structure for individual lab sessions in introductory E&M

### Target Learners
- undergraduate introductory physics students

### Learning Goals
- experimental procedure execution, conceptual preparation, and data analysis in physics labs

### Claims
- 

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring each virtual lab as a fixed simulation-session arc where the objective, theory, procedure steps and pre-lab questions prebrief students, the named simulation is enacted, and post-lab questions with data-analysis tables debrief by reconciling observed vs. calculated results

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Objective** (orient): [Objective](../elements/objective.md). States what the experiment investigates.
2. **Theory** (ground): [Conceptual Overviews](../elements/conceptual-overviews.md). Presents the relevant physical principles and equations.
3. **Procedure** (guide): [Procedural Information](../elements/procedural-information.md). Gives step-by-step instructions for the apparatus and named simulation.
4. **Pre-lab questions** (prebrief): [Structured Questioning](../elements/structured-questioning.md). Pose questions that prebrief students before the simulation.
5. **Simulation enactment** (enact): [Simulation](../elements/simulation.md). Students run the assigned OER simulation following the procedure.
6. **Post-lab questions** (debrief): [Debrief](../elements/debrief.md). Reconcile observed vs. calculated results through post-lab questions.
7. **Data analysis** (analyze): [Data Analysis](../elements/data-analysis.md). Complete calculations tables with percent-difference comparisons.

## Related Designs
- 

## Examples
-

## Key Sources
- Neel Haldolaarachchige and Kalani Hettiarachchilage. (2020). Introductory E & M Lab Manual for Virtual Teaching. https://phet.colorado.edu/en/simulation/coulombs-law
- Haldolaarachchige, N., & Hettiarachchilage, K. (2020). A Set of Virtual Experiments of Fluids, Waves, Thermodynamics, Optics, and Modern Physics for Virtual Teaching of Introductory Physics. Preprint. https://arxiv.org
