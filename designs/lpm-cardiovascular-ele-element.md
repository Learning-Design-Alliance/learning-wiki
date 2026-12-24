---
type: design
id: lpm-cardiovascular-ele-element
title: Interactive e-learning environment embedding a lumped-parameter cardiovascular model with virtual clinical cases
description: The e-learning environment (ELE) was built in Microsoft Powerpoint, published as a PDF and hosted on the Sheffield Minerva managed learning environment.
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

# Interactive e-learning environment embedding a lumped-parameter cardiovascular model with virtual clinical cases

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The e-learning environment (ELE) was built in Microsoft Powerpoint, published as a PDF and hosted on the Sheffield Minerva managed learning environment. It combined physiology modules, three pathology areas with interactive pre-computed lumped-parameter model results, and "Three virtual cases ... developed for each pathology to map the model information and help the students place the physiology and model results in clinical context", with built-in questions on diagnosis, treatment, pathophysiology and severity. Outputs were pre-computed rather than solved in real time.

## Design Implications

### Context
#### Requirements
- Requires access via a web-based learning environment (Minerva) and pre-computed model outputs so students need not solve the model in real time
#### Constraints
- Students were restricted to a two-week access period and the software was not downloadable; final iteration contained over 200 pages
- Results pre-computed, so users could not choose their own combinations of resistance, compliance and cardiac performance

### Target Learners
- undergraduate medical students at all stages of training

### Learning Goals
- understanding cardiovascular physiology and pathophysiology (hypertension, heart failure, haemorrhagic shock) in a clinical context

### Claims
- [Lpm Ele Improves Cvs Knowledge Questions](../claims/lpm-ele-improves-cvs-knowledge-questions.md) [+M]
- [Lpm Ele Positive Student Feedback](../claims/lpm-ele-positive-student-feedback.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Physiology modules** (build foundations): no wiki element named. Navigate the web-based physiology modules at their own pace before moving to pathology.
2. **Pathology model results** (explore models): no wiki element named. Inspect the pre-computed lumped-parameter model results for each pathology area.
3. **Virtual clinical cases** (apply in context): [Case-Based Learning](../elements/case-based-learning.md). Work through the virtual cases that map the model information into clinical context.
4. **Built-in questions** (check understanding): [Assess performance](../elements/assess-performance.md). Answer the built-in questions on diagnosis, treatment, pathophysiology and severity.

## Related Designs
- 

## Examples
-

## Key Sources
- Warriner DR, Bayley M, Shi Y, Lawford PV, Narracott A, Fenner J. (2017). Computer model for the cardiovascular system: development of an e-learning tool for teaching of medical students. BMC Medical Education. https://doi.org/10.1186/s12909-017-1058-1
