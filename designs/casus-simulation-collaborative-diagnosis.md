---
type: design
id: casus-simulation-collaborative-diagnosis
title: CASUS-based simulation of internist-radiologist collaboration for assessing information sharing
description: A computer-based simulation on the case-based learning platform CASUS in which learners, in the role of an internist, scan a patient file, request a radiologic test by filling in a request form choosing among 42 diffe...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: radkowitsch-a-2020
    resource: "https://www.egms.de/en/journals/zma/2020-37/zma001344.shtml"
    title: "Radkowitsch A, Fischer MR, Schmidmaier R, Fischer F. (2020). Learning to diagnose collaboratively: validating a simulation for medical students. GMS Journal for Medical Education. https://www.egms.de/en/journals/zma/2020-37/zma001344.shtml"
    author: Radkowitsch A, Fischer MR, Schmidmaier R, Fischer F
---

# CASUS-based simulation of internist-radiologist collaboration for assessing information sharing

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A computer-based simulation on the case-based learning platform CASUS in which learners, in the role of an internist, scan a patient file, request a radiologic test by filling in a request form choosing among 42 different combinations of methods and body parts, and share patient information or differential diagnoses. Only learners who appropriately justify their request receive the radiologic findings. It separately assesses information sharing (collaborative) and final diagnosis (individual).

## Design Implications

### Context
#### Requirements
- A fiction contract and technical familiarization were added to increase perceived control after pilot testing showed low dependability ratings
#### Constraints
- Developed for the specific context of radiologic test requests identified as problematic in interviews with seven practitioners

### Target Learners
- medical students
- internists and residents

### Learning Goals
- information sharing skills
- diagnostic accuracy
- diagnostic efficiency

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Fiction contract & familiarization** (prepare): no wiki element named. Enter the simulation through a fiction contract and technical familiarization added to increase perceived control.
2. **Scan the patient file** (orient): [Case-Based Learning](../elements/case-based-learning.md). Acting as the internist on the CASUS case-based platform, scan the patient file to take in the case.
3. **Request a radiologic test** (decide): [Decision-Making](../elements/decision-making.md). Fill in the request form, choosing among 42 different combinations of methods and body parts.
4. **Justify the request** (justify): [Justification & Argumentation](../elements/justification-argumentation.md). Appropriately justify the request, since only justified requests unlock the radiologic findings.
5. **Share with the radiologist** (collaborate): no wiki element named. Exchange patient information or differential diagnoses with the radiologist as the collaborative, assessed information-sharing step.
6. **Render the final diagnosis** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Deliver a final diagnosis that is individually assessed, separately from the collaborative information-sharing score.

## Related Designs
- 

## Examples
-

## Key Sources
- Radkowitsch A, Fischer MR, Schmidmaier R, Fischer F. (2020). Learning to diagnose collaboratively: validating a simulation for medical students. GMS Journal for Medical Education. https://www.egms.de/en/journals/zma/2020-37/zma001344.shtml
