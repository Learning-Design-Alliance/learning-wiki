---
type: design
id: three-python-ft-lab-activities-colab
title: "Three Python-based Colab laboratory activities on the Fourier transform: audio signals, FT-NMR FID, and FT-IR interferogram"
description: The article introduces a series of three self-contained Jupyter-notebook laboratory activities that guide students from qualitative to practical understanding of the Fourier transform.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: anthony-j-dominic-iii-2024
    resource: "https://arxiv.org/abs/2410.09619"
    title: "Anthony J. Dominic III, Nicholas L. Cipolla, William C. Pfalzgraff, Jeffery A. Jankowski, Rebecca J. Rapf, and Andrés Montoya-Castillo. (2024). A pedagogical tour of the Fourier transform with applications to NMR and IR spectroscopy. https://arxiv.org/abs/2410.09619"
    author: Anthony J. Dominic III, Nicholas L. Cipolla, William C. Pfalzgraff, Jeffery A. Jankowski, Rebecca J. Rapf, and Andrés Montoya-Castillo
---

# Three Python-based Colab laboratory activities on the Fourier transform: audio signals, FT-NMR FID, and FT-IR interferogram

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article introduces a series of three self-contained Jupyter-notebook laboratory activities that guide students from qualitative to practical understanding of the Fourier transform. Activity 1 analyzes musical chords generated in Python, Activity 2 builds and analyzes model FT-NMR and FT-IR datasets, and Activity 3 processes an experimental 2-butanone FID with zero-padding and windowing. The authors state they "present a series of three self-contained, Python-based laboratory activities designed for undergraduates to understand the FT" and apply it to audio signals, an IR interferogram, and an NMR FID. Activities run on Google Colab to avoid local software installation.

## Design Implications

### Context
#### Requirements
- A Google Colab-compatible environment and the freely available notebooks from the article's GitHub repository; no prior coding knowledge is required of student or instructor because a prelab introduces Python.
#### Constraints
- As written the activities require two three-hour laboratory sessions; the authors encourage instructors to adapt modules to fit time constraints.

### Target Learners
- third- and fourth-year undergraduate chemistry students in analytical or physical chemistry courses

### Learning Goals
- qualitative, quantitative, and practical understanding of the Fourier transform and its role in NMR and IR spectroscopy

### Claims
- [Ft Lab Activities Completed Manageable Unknown Identified](../claims/ft-lab-activities-completed-manageable-unknown-identified.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prelab** (prepare): [Provide guidance](../elements/provide-guidance.md). A prelab introduces Python so no prior coding knowledge is required.
2. **Activity 1: musical chords** (explore qualitatively): [Data Analysis](../elements/data-analysis.md). Students analyze musical chords generated in Python to understand the FT qualitatively.
3. **Activity 2: model datasets** (model quantitatively): [Simulation](../elements/simulation.md). Students build and analyze model FT-NMR and FT-IR datasets.
4. **Activity 3: experimental FID** (apply practically): [Application](../elements/application.md). Students process an experimental 2-butanone FID with zero-padding and windowing.

## Related Designs

- [Computational thinking tasks using Jupyter Notebooks in the physics laboratory](ct-jupyter-notebook-physics-lab-element.md)
- [Trifecta framework: combining qualitative, quantitative, and practical understanding of the Fourier transform](ft-trifecta-qualitative-quantitative-practical.md)

## Examples
-

## Key Sources
- Anthony J. Dominic III, Nicholas L. Cipolla, William C. Pfalzgraff, Jeffery A. Jankowski, Rebecca J. Rapf, and Andrés Montoya-Castillo. (2024). A pedagogical tour of the Fourier transform with applications to NMR and IR spectroscopy. https://arxiv.org/abs/2410.09619
