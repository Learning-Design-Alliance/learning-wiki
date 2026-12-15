---
type: design
id: guided-black-box-modeling-sequence
title: "Guided black-box modeling sequence: data organization, representation construction, breakdown, and reconstruction"
description: "A laboratory activity pattern in which a familiar physical system is treated as a black box defined by observable input–output relations, and students proceed through a modeling sequence in which \"preliminary observat..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: kazumasa-kushida-2026
    title: "Kazumasa Kushida. (2026). From data to structure: Construction, breakdown, and reconstruction of an empirical representation in a black-box RC circuit."
    author: Kazumasa Kushida
---

# Guided black-box modeling sequence: data organization, representation construction, breakdown, and reconstruction

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 design), `q1`–`q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
A laboratory activity pattern in which a familiar physical system is treated as a black box defined by observable input–output relations, and students proceed through a modeling sequence in which "preliminary observation and variable selection are followed by data collection, scaling and data collapse, graphical linearization through variable transformations, and construction of an empirical representation". The framing is "guided rather than discovery-based": experimental conditions, measurement procedures, and graphical tasks are provided while the functional form and circuit-theoretical interpretation are withheld. A deliberately engineered breakdown (testing the discharging representation with charging data) makes representation diagnosis and revision experimentally explicit.

## Design Implications

### Context
#### Requirements
- The instructor provides experimental conditions, measurement procedures, and graphical tasks while withholding the standard circuit-theoretical description (the differential equation, its exponential solutions, and the conventional interpretation of RC as the time constant).
#### Constraints
- The article states it does not report a controlled study of student learning outcomes; informal observations were not collected through a systematic survey or structured instrument.

### Target Learners
- introductory undergraduate physics laboratory students working in groups of two or three

### Learning Goals
- organizing data across conditions through scaling and data collapse
- proposing, testing, diagnosing, and revising empirical representations

### Claims

- Rc Discharging Data Collapse T Over Rc [+M]
- Rc Charging Breakdown Lnv Not Linear [+M]
- [Informal student observations suggest withholding standard formulas shifted attention to graphical structure, but the article reports no controlled learning-outcome evidence](../claims/rc-black-box-informal-student-observations.md) [+W]
- [Graduate students with lock-in research experience commonly hold the misconception that the lock-in's output frequency equals the signal frequency, treating the instrument as a black box.](../claims/lockin-output-frequency-equals-signal-misconception.md) [+W]

## Patterns Used
- [Modeling Cycle](../patterns/modeling-cycle.md): running its guided black-box sequence as an iterative empirical-modeling cycle: students build an explicit representation from observation and data collapse, test it against new conditions (the engineered charging-data breakdown), and diagnose and revise the representation when it fails

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Black-box observation** (orient): [Guided Inquiry](../elements/guided-inquiry.md). Treat the RC circuit as a black box and select variables from observable input–output relations.
2. **Data collection** (measure): [Experimentation](../elements/experimentation.md). Collect data under instructor-provided experimental conditions and measurement procedures.
3. **Scaling and data collapse** (organize): [Data Analysis](../elements/data-analysis.md). Organize data across conditions through scaling and data collapse.
4. **Graphical linearization** (transform): [Creating Visual Representations](../elements/creating-visual-representations.md). Linearize the data graphically by transforming variables.
5. **Representation construction** (model): [Invention](../elements/invention.md). Build an empirical representation while the standard circuit-theoretical description is withheld.
6. **Engineered breakdown** (test): [Hypothesis Testing](../elements/hypothesis-testing.md). Test the discharging representation against charging data and confront its failure.
7. **Diagnosis and revision** (revise): [Model Revision](../elements/model-revision.md). Diagnose why the representation failed and revise it.

## Related Designs

- [Transparency-first design pattern: exploratory device-familiarization exercise with visualization before data collection](transparency-first-device-familiarization.md)

## Examples
-

## Key Sources
- Kazumasa Kushida. (2026). From data to structure: Construction, breakdown, and reconstruction of an empirical representation in a black-box RC circuit.
