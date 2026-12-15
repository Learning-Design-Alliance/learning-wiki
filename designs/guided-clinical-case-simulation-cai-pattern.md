---
type: design
id: guided-clinical-case-simulation-cai-pattern
title: "Guided simulation of clinical cases as the CAI's core learning design"
description: "The CAI's instructional pattern is a step-by-step guided simulation: the user registers a patient, then moves through hierarchical menu levels in the Medical History, Diagnoses and Quality of Life modules, filling in..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: garcía-de-diego-laura-2015
    resource: "https://doi.org/10.1371/journal.pone.0126345"
    title: "García de Diego Laura, Cuervo Marta, Martínez J. Alfredo. (2015). Development of a Learning-Oriented Computer Assisted Instruction Designed to Improve Skills in the Clinical Assessment of the Nutritional Status: A Pilot Evaluation. PLoS ONE. https://doi.org/10.1371/journal.pone.0126345"
    author: García de Diego Laura, Cuervo Marta, Martínez J. Alfredo
---

# Guided simulation of clinical cases as the CAI's core learning design

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The CAI's instructional pattern is a step-by-step guided simulation: the user registers a patient, then moves through hierarchical menu levels in the Medical History, Diagnoses and Quality of Life modules, filling in screen formats while algorithms display learning material based on validated clinical tools. The authors state the CAI 'guides the user in performing simulations of clinical cases', helping learners integrate nutritional data, patient information and professional knowledge to support clinical reasoning.

## Design Implications

### Context
#### Requirements
- Algorithms that display learning material as the user fills in screen fields, drawing on a database of validated questionnaires, clinical guidelines and disease risk calculation tools
#### Constraints
- Designed for nutritional assessment simulation rather than real patient care; participants noted time cost of filling all areas without a search engine

### Target Learners
- nutrition students
- health professionals
- clinical specialists

### Learning Goals
- nutritional status assessment
- clinical reasoning
- diagnosis of nutrition-related diseases

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Register the patient** (case setup): [Simulation](../elements/simulation.md). The user registers a patient to begin the simulated clinical case.
2. **Navigate the modules** (navigate content): [Hypertext Navigation](../elements/hypertext-navigation.md). The user moves through hierarchical menu levels in the Medical History, Diagnoses and Quality of Life modules.
3. **Fill in screen formats** (guided entry): [Provide guidance](../elements/provide-guidance.md). The user fills in screen fields while algorithms display learning material based on validated clinical tools.
4. **Integrate for clinical reasoning** (build reasoning): [Application of Knowledge](../elements/application-of-knowledge.md). The learner integrates nutritional data, patient information and professional knowledge to support clinical reasoning.

## Related Designs
- 

## Examples
-

## Key Sources
- García de Diego Laura, Cuervo Marta, Martínez J. Alfredo. (2015). Development of a Learning-Oriented Computer Assisted Instruction Designed to Improve Skills in the Clinical Assessment of the Nutritional Status: A Pilot Evaluation. PLoS ONE. https://doi.org/10.1371/journal.pone.0126345
