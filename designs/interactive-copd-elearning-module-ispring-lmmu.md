---
type: design
id: interactive-copd-elearning-module-ispring-lmmu
title: Interactive COPD e-learning module with virtual patient, quizzes, and interactive interfaces (iSpring Suite on Moodle)
description: An asynchronous e-learning module on COPD developed with iSpring Suite and delivered via Moodle for the intervention arm of the RCT.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: schnieders-e-2022
    resource: "https://doi.org/10.2196/34751"
    title: "Schnieders E, Röhr F, Mbewe M, Shanzi A, Berner-Rodoreda A, Barteit S, Louis VR, Andreadis P, Syakantu G, Neuhann F. (2022). Real-life Evaluation of an Interactive Versus Noninteractive e-Learning Module on Chronic Obstructive Pulmonary Disease for Medical Licentiate Students in Zambia: Web-Based, Mixed Methods Randomized Controlled Trial. JMIR Medical Education. https://doi.org/10.2196/34751"
    author: Schnieders E, Röhr F, Mbewe M, Shanzi A, Berner-Rodoreda A, Barteit S, Louis VR, Andreadis P, Syakantu G, Neuhann F
---

# Interactive COPD e-learning module with virtual patient, quizzes, and interactive interfaces (iSpring Suite on Moodle)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An asynchronous e-learning module on COPD developed with iSpring Suite and delivered via Moodle for the intervention arm of the RCT. It 'included interactive interfaces, quizzes, and a virtual patient', specifically 'interactive interfaces including drag and drop options', interactive X-ray images, a puzzle, 'a 10-step virtual patient, including different question paths representing a typical COPD exacerbation case', and 3 multiple-choice quizzes with feedback. It incorporated the adult learning principles of Taylor and Hamdy, with dissonance and refinement phases.

## Design Implications

### Context
#### Requirements
- Access to the Moodle e-learning platform and an electronic device; the modules were uploaded for asynchronous web-based use
#### Constraints
- The interactive presentation could not be saved as a PDF file, so no offline PDF fallback was possible for intervention students
- The graphics were poorly presented on students' phones, and going back and reviewing the module was difficult

### Target Learners
- Medical licentiate students (second, third, and fourth year) at Levy Mwanawasa Medical University, Zambia

### Learning Goals
- COPD definition, epidemiology, etiology, symptoms, diagnosis, severity assessment, differential diagnosis, therapy, and prognosis at the medical licentiate curriculum level

### Claims
- [Access Barriers Dropout Interactive Module Zambia](../claims/access-barriers-dropout-interactive-module-zambia.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Interactive interfaces** (Explore): no wiki element named. Move asynchronously through the module's drag-and-drop interfaces, interactive X-ray images, and puzzle.
2. **Virtual patient (dissonance)** (Challenge): [Case-Based Learning](../elements/case-based-learning.md). Step through a 10-step virtual patient COPD exacerbation case, choosing among different question paths.
3. **Quizzes (refinement)** (Refine): [Quizzes](../elements/quizzes.md). Complete 3 multiple-choice quizzes whose feedback consolidates and refines understanding.

## Related Designs

- [Two interactive e-learning modules: DPR interpretation and a virtual dental clinic for communication skills](dpr-vdc-interactive-elearning-modules.md)
- [Moodle-based interactive reproductive health e-learning module with lesson quizzes, pre/post module quizzes and online interaction tools](moodle-rh-elearning-module.md)

## Examples
-

## Key Sources
- Schnieders E, Röhr F, Mbewe M, Shanzi A, Berner-Rodoreda A, Barteit S, Louis VR, Andreadis P, Syakantu G, Neuhann F. (2022). Real-life Evaluation of an Interactive Versus Noninteractive e-Learning Module on Chronic Obstructive Pulmonary Disease for Medical Licentiate Students in Zambia: Web-Based, Mixed Methods Randomized Controlled Trial. JMIR Medical Education. https://doi.org/10.2196/34751
