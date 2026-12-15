---
type: design
id: antimony-coherent-phonon-pump-probe-undergrad-experiment
title: Undergraduate pump-probe experiment measuring coherent a1g phonons in antimony via transient reflectivity
description: "The experiment is an undergraduate physical chemistry lab in which students measure the transient reflectivity of a single-crystal antimony sample with an 800 nm femtosecond Ti:Sapphire laser."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: ilana-j-porter-2023
    resource: "https://pubs.acs.org/journal/jceda8"
    title: "Ilana J. Porter, Michael W. Zuerch, Anne M. Baranger, Stephen R. Leone. (2023). Coherent Phonons in Antimony: an Undergraduate Physical Chemistry Solid-State Ultrafast Laser Spectroscopy Experiment. Journal of Chemical Education. https://pubs.acs.org/journal/jceda8"
    author: Ilana J. Porter, Michael W. Zuerch, Anne M. Baranger, Stephen R. Leone
---

# Undergraduate pump-probe experiment measuring coherent a1g phonons in antimony via transient reflectivity

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The experiment is an undergraduate physical chemistry lab in which students measure the transient reflectivity of a single-crystal antimony sample with an 800 nm femtosecond Ti:Sapphire laser. Per the article, students "measure the pump-probe reflectivity of a single-crystal antimony sample to determine the period of coherent phonon oscillations initiated by an ultrafast pulse excitation, which is analyzed by fitting to a sine wave." The setup fits on a 2 foot by 4 foot optical table and uses LabVIEW control, a delay stage, and lock-in detection.

## Design Implications

### Context
#### Requirements
- A mode-locked femtosecond oscillator (the Coherent Vitara-S) is the most costly item required; pump pulses above approximately 1 nJ at the sample and pulses under approximately 100 fs are required for adequate transient signals.
- Students first complete a one-hour prelab lecture and prelab questions before attempting the lab.
#### Constraints
- The procedure is designed so students never align the class 4 laser beam or view it with the safety enclosure opened; student alignment would require close supervision due to potential retinal damage and skin burns.

### Target Learners
- upper-division undergraduate physical chemistry laboratory students

### Learning Goals
- concepts in solid-state chemistry including phonons, coherence and quantum superposition
- concepts of ultrafast spectroscopy including pump-probe technique, autocorrelation and lock-in amplification

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prelab lecture** (orient): [Conceptual Overviews](../elements/conceptual-overviews.md). Students complete a one-hour prelab lecture introducing the experiment before attempting the lab.
2. **Prelab questions** (check readiness): [Formative Assessment](../elements/formative-assessment.md). Students answer prelab questions before attempting the lab.
3. **Pump-probe measurement** (measure): [Experimentation](../elements/experimentation.md). Students measure the pump-probe reflectivity of a single-crystal antimony sample to determine the period of coherent phonon oscillations.
4. **Sine-wave fitting** (analyze): [Data Analysis](../elements/data-analysis.md). The measured reflectivity is analyzed by fitting to a sine wave.

## Related Designs
- Displacive Excitation Coherent Phonons Decp Theory

## Examples
-

## Key Sources
- Ilana J. Porter, Michael W. Zuerch, Anne M. Baranger, Stephen R. Leone. (2023). Coherent Phonons in Antimony: an Undergraduate Physical Chemistry Solid-State Ultrafast Laser Spectroscopy Experiment. Journal of Chemical Education. https://pubs.acs.org/journal/jceda8
