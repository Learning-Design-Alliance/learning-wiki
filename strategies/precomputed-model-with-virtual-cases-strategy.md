---
type: strategy
id: precomputed-model-with-virtual-cases-strategy
title: Pair pre-computed physiological model outputs with virtual clinical cases and embedded questions to ground pathophysiology in clinical context
description: "The article's implementable recipe: use a simple, clinician-familiar model whose outputs (blood pressure, stroke volume, heart rate) are matched to guideline-defined disease stages, display results in tabular and grap..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-09
sources:
  - id: warriner-dr-2017
    resource: "https://doi.org/10.1186/s12909-017-1058-1"
    title: "Warriner DR, Bayley M, Shi Y, Lawford PV, Narracott A, Fenner J. (2017). Computer model for the cardiovascular system: development of an e-learning tool for teaching of medical students. BMC Medical Education. https://doi.org/10.1186/s12909-017-1058-1"
    author: Warriner DR, Bayley M, Shi Y, Lawford PV, Narracott A, Fenner J
---

# Pair pre-computed physiological model outputs with virtual clinical cases and embedded questions to ground pathophysiology in clinical context

> **Strategy** · [All strategies](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The article's implementable recipe: use a simple, clinician-familiar model whose outputs (blood pressure, stroke volume, heart rate) are matched to guideline-defined disease stages, display results in tabular and graphical formats such as pressure-volume loops, and anchor them in virtual cases comprising "a brief history, examination findings and previous investigations where relevant" with questions on diagnosis, treatment, pathophysiology and severity. This lets students classify disease severity and study physiological processes interactively rather than reading about them.

## Design Implications

### Context
#### Requirements
- Pre-compute model outputs before exposing the environment to minimise difficulties in using the model and ensure timeliness
#### Constraints
- A delicate balance was needed between adding model detail (risking bewildering students with little physics background) and embedding the model so deeply its purpose was lost

### Target Learners
- undergraduate medical students

### Target Learning Goals
- classifying disease severity and understanding abnormal cardiovascular physiology in clinical context

### Affordances
- Lumped Parameter Cardiovascular Model Theory

## Claims

- [Medical students answered more cardiovascular knowledge questions correctly after optional access to an LPM-based e-learning environment than before, in an uncontrolled pre-post test](../claims/lpm-ele-improves-cvs-knowledge-questions.md) [+W]
- [Medical students rated a model-based cardiovascular e-learning environment favourably and asked for more clinical cases, fewer abbreviations and less information per page](../claims/lpm-ele-positive-student-feedback.md) [+W]
- [Baseline (pre-exposure) question performance improved between iterations of the environment, attributed by the authors to more senior student cohorts](../claims/baseline-improvement-between-iterations.md) [~W]

## Related Strategies
- 

## Examples
-

## Key Sources
- Warriner DR, Bayley M, Shi Y, Lawford PV, Narracott A, Fenner J. (2017). Computer model for the cardiovascular system: development of an e-learning tool for teaching of medical students. BMC Medical Education. https://doi.org/10.1186/s12909-017-1058-1
