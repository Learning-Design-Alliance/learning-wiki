---
type: design
id: lpm-ele-structure-pattern
title: E-learning environment structured as physiology modules plus pathology areas with model results and virtual cases
description: "The environment's instructional design combined general and topic-specific components: \"The environment comprised a general introduction, modules on basic cardiovascular physiology and the three areas of pathology sub..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: warriner-dr-2017
    resource: "https://doi.org/10.1186/s12909-017-1058-1"
    title: "Warriner DR, Bayley M, Shi Y, Lawford PV, Narracott A, Fenner J. (2017). Computer model for the cardiovascular system: development of an e-learning tool for teaching of medical students. BMC Medical Education. https://doi.org/10.1186/s12909-017-1058-1"
    author: Warriner DR, Bayley M, Shi Y, Lawford PV, Narracott A, Fenner J
---

# E-learning environment structured as physiology modules plus pathology areas with model results and virtual cases

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The environment's instructional design combined general and topic-specific components: "The environment comprised a general introduction, modules on basic cardiovascular physiology and the three areas of pathology sub-divided into aetiology, epidemiology, pathophysiology, treatments, interactive model results and virtual clinical cases." Questions were embedded in the text at two levels — on model parameters (e.g. how to model hypertension with the LPM) and on the disease itself (e.g. how a heart failure patient would be treated) — with sequential Back/Proceed navigation and a jump navigation tab.

## Design Implications

### Context
#### Requirements
- Embeds assessment questions within the content so the environment includes both interactive and assessment elements
#### Constraints
- Maintaining a structured design became challenging in the final iteration, which contained over 200 pages, though users were not required to interact with each page sequentially

### Target Learners
- undergraduate medical students

### Learning Goals
- cardiovascular physiology and pathophysiology knowledge; disease classification and severity grading

### Claims
- [Lpm Ele Improves Cvs Knowledge Questions](../claims/lpm-ele-improves-cvs-knowledge-questions.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **General introduction** (orients): [Conceptual Overviews](../elements/conceptual-overviews.md). Introduces learners to the environment's overall structure before the topic modules.
2. **Cardiovascular physiology modules** (builds foundations): [Hypertext Navigation](../elements/hypertext-navigation.md). Learners move through the basic cardiovascular physiology modules using Back/Proceed and jump navigation.
3. **Pathology areas** (extends content): no wiki element named. Learners study each pathology area from aetiology and epidemiology through pathophysiology and treatments.
4. **Embedded questions** (assesses): [Structured Questioning](../elements/structured-questioning.md). Learners answer questions embedded in the text at two levels, on model parameters and on the disease itself.
5. **Interactive model results** (explores models): [Simulation](../elements/simulation.md). Learners interact with model results, for example modelling hypertension with the LPM.
6. **Virtual clinical cases** (applies): [Case-Based Learning](../elements/case-based-learning.md). Learners apply the physiology and pathology content in virtual clinical cases.

## Related Designs
- 

## Examples
-

## Key Sources
- Warriner DR, Bayley M, Shi Y, Lawford PV, Narracott A, Fenner J. (2017). Computer model for the cardiovascular system: development of an e-learning tool for teaching of medical students. BMC Medical Education. https://doi.org/10.1186/s12909-017-1058-1
