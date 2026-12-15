---
type: design
id: dv-praktikum-datenverarbeitung-physik
title: "DV-Praktikum „Datenverarbeitung in der Physik\" – mandatory first-semester Python/Jupyter data-processing practicum"
description: "A mandatory computer practicum \"Datenverarbeitung in der Physik\" introduced in winter semester 2018/19 and anchored in the first subject semester after a successful pilot."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: m-krieger-2022
    resource: "https://www.nfdi.de/"
    title: "M. Krieger, H.B. Weber, C. van Eldik. (2022). Datenkompetenz im Physikstudium – ein Erfahrungsbericht. Physik Journal 21 (2022) Nr. 12, S. 42, Wiley-VCH. https://www.nfdi.de/"
    author: M. Krieger, H.B. Weber, C. van Eldik
---

# DV-Praktikum „Datenverarbeitung in der Physik" – mandatory first-semester Python/Jupyter data-processing practicum

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A mandatory computer practicum "Datenverarbeitung in der Physik" introduced in winter semester 2018/19 and anchored in the first subject semester after a successful pilot. It runs weekly for two hours with tutor-guided team programming tasks and is accompanied by an interactive online course covering "Messunsicherheiten und Fehlerfortpflanzung, Interpolation, Fitten von Daten", Monte-Carlo simulations, Fourier transformations, numerical integration, differential equations, plotting, and good scientific practice. Python is used with numpy, scipy and matplotlib in Jupyter-Notebooks.

## Design Implications

### Context
#### Requirements
- A uniform, widely used programming language (Python) with free, well-curated base libraries, and Jupyter-Notebooks that let code, results and documentation share one document.
#### Constraints
- The practicum is placed before the Grundpraktikum (which starts in the second semester) to make curricular room in a tightly packed timetable.

### Target Learners
- first-semester physics bachelor students

### Learning Goals
- data processing and data analysis competence
- measurement uncertainty and error propagation
- numerical methods
- good scientific practice

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Interactive online course** (content study): no wiki element named. Works through the accompanying interactive online course on measurement uncertainty, fitting, Monte-Carlo, Fourier and other data-processing topics.
2. **Weekly team programming session** (guided practice): [Guided Practice](../elements/guided-practice.md). Solves tutor-guided team programming tasks in Python with numpy, scipy and matplotlib in Jupyter-Notebooks.

## Related Designs
- 

## Examples
-

## Key Sources
- M. Krieger, H.B. Weber, C. van Eldik. (2022). Datenkompetenz im Physikstudium – ein Erfahrungsbericht. Physik Journal 21 (2022) Nr. 12, S. 42, Wiley-VCH. https://www.nfdi.de/
