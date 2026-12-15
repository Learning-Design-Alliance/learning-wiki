---
type: design
id: patient-specific-3d-anatomical-models-cholecystectomy
title: Patient-specific interactive 3D anatomical models reconstructed from CT scans for three anatomical variants
description: "Three anatomical variations were modelled: \"normal anatomy\" (NA), \"short cystic duct\" (SCD) and \"double cystic artery\" (DA)."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: yiasemidou-m-2018
    resource: "https://doi.org/10.1007/s00464-017-5788-2"
    title: "Yiasemidou M, Galli R, Glassman D, Tang M, Aziz R, Jayne D, Miskovic D. (2018). Patient-specific mental rehearsal with interactive visual aids: a path worth exploring? Surgical Endoscopy. https://doi.org/10.1007/s00464-017-5788-2"
    author: Yiasemidou M, Galli R, Glassman D, Tang M, Aziz R, Jayne D, Miskovic D
---

# Patient-specific interactive 3D anatomical models reconstructed from CT scans for three anatomical variants

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Three anatomical variations were modelled: "normal anatomy" (NA), "short cystic duct" (SCD) and "double cystic artery" (DA). For each, a 3D model was reconstructed manually from an anonymised CT scan using in-house software (Volume Viewer, University of Leeds) and exported to open-source visualisation software (MeshLab). Group B reviewed the model matching each case's anatomy at most checklist steps before each simulated procedure, while Group A was informed of the variation but had no model access.

## Design Implications

### Context
#### Requirements
- Access to anonymised CT scans, 3D reconstruction software, and 3D model viewing software with training in its use
#### Constraints
- The fusion of mental rehearsal and anatomical models does not require a simulator and can be practiced repeatedly on a personal computer, but the study was conducted in a simulation suite rather than a clinical environment

### Target Learners
- Medical students and surgical trainees preparing for patient-specific procedures

### Learning Goals
- Pre-operative preparation incorporating patient-specific anatomical variation

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Model review** (prepare): [Concrete Modeling](../elements/concrete-modeling.md). Reviews the 3D model matching the case's anatomy at most checklist steps before the procedure.
2. **Mental rehearsal** (rehearse): no wiki element named. Fuses mental rehearsal with the anatomical model, practiced repeatedly on a personal computer.
3. **Simulated procedure** (perform): [Simulation](../elements/simulation.md). Undertakes the simulated procedure for the patient-specific anatomical variant.

## Related Designs
- 

## Examples
-

## Key Sources
- Yiasemidou M, Galli R, Glassman D, Tang M, Aziz R, Jayne D, Miskovic D. (2018). Patient-specific mental rehearsal with interactive visual aids: a path worth exploring? Surgical Endoscopy. https://doi.org/10.1007/s00464-017-5788-2
