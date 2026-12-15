---
type: design
id: make-an-oscillator-making-project
title: "The 'Make an Oscillator' making project in the Tufts computational physics course"
description: "The oscillator project is the course element the article analyzes, 'included in the Spring 2019, Spring 2020 and Spring 2021 offerings of the course; each of these iterations involved 18 - 30 students.' Students make..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: a-m-phillips-2022
    resource: "https://arxiv.org/abs/2203.04134"
    title: "A. M. Phillips, E. J. Gouvea, B. E. Gravel, P.-H. Beauchemin, and T. J. Atherton. (2022). Physicality, Modeling and Agency in a Computational Physics Class. https://arxiv.org/abs/2203.04134"
    author: A. M. Phillips, E. J. Gouvea, B. E. Gravel, P.-H. Beauchemin, and T. J. Atherton
---

# The 'Make an Oscillator' making project in the Tufts computational physics course

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 qualitative), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The oscillator project is the course element the article analyzes, 'included in the Spring 2019, Spring 2020 and Spring 2021 offerings of the course; each of these iterations involved 18 - 30 students.' Students make physical oscillators from provided materials, share prototypes, characterize motion experimentally (e.g. with Tracker), and build a computational model of one oscillator, comparing and refining both experiment and model. All groups submitted executable Jupyter notebooks, documentation, reports and self-assessments; Slack served as the communication platform.

## Design Implications

### Context
#### Requirements
- Python and Jupyter as the recommended computation environment
- Teams of 3-4 students with group work as the majority of class time
#### Constraints
- The 2019 implementation analyzed here was 'most thoroughly documented through video recording and not disrupted by the COVID-19 pandemic'

### Target Learners
- undergraduate and graduate students with some programming experience

### Learning Goals
- computational modeling of physical phenomena
- experimental characterization of oscillatory motion

### Claims
- [Students Engage Nonlinear Computational Modeling Practices](../claims/students-engage-nonlinear-computational-modeling-practices.md) [+W]

## Patterns Used
- [Generate-Compare-Revise Cycles](../patterns/generate-compare-revise-cycles.md): students commit to their own computational model of an oscillator, then repeatedly juxtapose it with experimental measurements of the physical oscillator's motion and refine both model and experiment in light of the comparison

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Make physical oscillator** (build): [Concrete Modeling](../elements/concrete-modeling.md). Students make physical oscillators from the provided materials.
2. **Share prototypes** (share): no wiki element named. Groups share their oscillator prototypes with peers.
3. **Characterize motion experimentally** (measure): [Data Analysis](../elements/data-analysis.md). Teams characterize the oscillator's motion experimentally, e.g. with Tracker.
4. **Build computational model** (model): [Generative Processing](../elements/generative-processing.md). Each group builds a computational model of one oscillator.
5. **Compare and refine** (iterate): [Model Revision](../elements/model-revision.md). Students repeatedly juxtapose the computational model with experimental measurements and refine both model and experiment.
6. **Submit project artifacts** (submit): [Submission](../elements/submission.md). All groups submit executable Jupyter notebooks, documentation, reports and self-assessments.

## Related Designs
- Computational Making Oscillator Project Structure

## Examples
-

## Key Sources
- A. M. Phillips, E. J. Gouvea, B. E. Gravel, P.-H. Beauchemin, and T. J. Atherton. (2022). Physicality, Modeling and Agency in a Computational Physics Class. https://arxiv.org/abs/2203.04134
