---
type: design
id: cadaver-flipped-five-step-skill-training-pattern
title: Two-phase, five-step emergency skill training combining flipped pre-training preparation, cadaver-lab practice with formative assessment, and summative supervision-level assessment
description: "The program follows a two-phase, five-step structure for procedural skill training: a cognitive phase of reading/visualization and viewing demonstrations, then a psychomotor phase of formative simulator assessment, su..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: zante-bjoern-2020
    resource: "https://doi.org/10.1186/s12909-020-02419-4"
    title: "Zante Bjoern, Schefold Joerg C. (2020). Simulation training for emergency skills: effects on ICU fellows’ performance and supervision levels. BMC Medical Education. https://doi.org/10.1186/s12909-020-02419-4"
    author: Zante Bjoern, Schefold Joerg C
---

# Two-phase, five-step emergency skill training combining flipped pre-training preparation, cadaver-lab practice with formative assessment, and summative supervision-level assessment

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The program follows a two-phase, five-step structure for procedural skill training: a cognitive phase of reading/visualization and viewing demonstrations, then a psychomotor phase of formative simulator assessment, summative assessment, and performance on patients. Fellows received "literature and video documents along with the departmental standard operating procedures (SOP)" individually before training, then practiced on human cadavers in groups of "a maximum of six fellows with two experienced attending consultants", with formative assessment during training and a summative post-training supervision-level assessment.

## Design Implications

### Context
#### Requirements
- Pre-training individual preparation with literature, videos, and departmental SOPs
- Small learner-to-teacher ratio (maximum six fellows with two attending consultants)
- Cadaver laboratory setting for safe repetition of emergency skills
#### Constraints
- The article notes "try and error" for emergency skills should be avoided in direct patient care and performed in simulated training instead
- Retention of emergency skills is time-dependent, with repetition (e.g. every 6 months) likely required to sustain performance

### Target Learners
- ICU fellows in a tertiary care academic hospital

### Learning Goals
- Emergency procedural skills: chest tube insertion, pericardiocentesis, cricothyroidotomy

### Claims
- [Cadaver Training Reduced Sl Chest Tube Insertion](../claims/cadaver-training-reduced-sl-chest-tube-insertion.md) [+M]
- [Cadaver Training Reduced Sl Pericardiocentesis](../claims/cadaver-training-reduced-sl-pericardiocentesis.md) [+M]
- [Cadaver Training Reduced Sl Cricothyroidotomy](../claims/cadaver-training-reduced-sl-cricothyroidotomy.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): Sequences emergency procedural skill training for ICU fellows as cognitive pre-learning (readings, videos, SOPs), expert video demonstration, feedback-rich cadaver-lab practice with formative assessment, a summative supervision-level performance assessment, and subsequent performance on real patients, with periodic repetition to maintain the skill

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-training preparation** (prepare): [Assigned Readings](../elements/assigned-readings.md). Fellows individually study literature, videos, and departmental SOPs before training.
2. **Viewing demonstrations** (demonstrate): [Demonstration](../elements/demonstration.md). Learners view expert demonstrations of the emergency procedures.
3. **Cadaver-lab practice** (practice): [Formative Assessment](../elements/formative-assessment.md). Small groups practice the emergency skills on cadavers with formative assessment during training.
4. **Summative assessment** (assess): [Summative Assessment](../elements/summative-assessment.md). Fellows complete a post-training supervision-level assessment of each skill.
5. **Performance on patients** (perform): [Whole-task performance](../elements/whole-task-performance.md). Fellows perform the procedures on real patients.
6. **Maintenance repetition** (maintain): [Spaced Repetition](../elements/spaced-repetition.md). Skills are repeated periodically, about every six months, to sustain performance.

## Related Designs
- 

## Examples
-

## Key Sources
- Zante Bjoern, Schefold Joerg C. (2020). Simulation training for emergency skills: effects on ICU fellows’ performance and supervision levels. BMC Medical Education. https://doi.org/10.1186/s12909-020-02419-4
