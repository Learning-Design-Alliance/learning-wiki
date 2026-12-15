---
type: design
id: feedback-based-mpmri-training-platform
title: Feedback-based prostate mpMRI training platform
description: A custom platform used in the study that enabled standardized entry of PI-RADSv2.1 scores, PI-QUALv2 quality scores, EPE grades, and lesion locations marked as a single T2 slice, with automatic recording of readout time.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: stegarescu-pavel-2025
    resource: "https://doi.org/10.1007/s00330-025-12177-w"
    title: "Stegarescu Pavel, Burian Egon, Lutz Amelie, Perlis Nathan, Grosse Ulrich, Avramovic Nemanja, Benev Stoyan, Bolz Constantin, Götz Pia, Koschler Marc, Kostova Joana, Macek Ana, Martin Mens Abigail, Namdar Khashayar, Popa Ioan, Satari Aileen, Schmidt Sydney, Töckelt Feri, Wiegele Roman, Klein Jan, Herrmann Thomas, Andreisek Gustav, Deniffel Dominik. (2025). Prostate MRI learning curves: establishing training benchmarks for radiology and urology trainees. European Radiology. https://doi.org/10.1007/s00330-025-12177-w"
    author: Stegarescu Pavel, Burian Egon, Lutz Amelie, Perlis Nathan, Grosse Ulrich, Avramovic Nemanja, Benev Stoyan, Bolz Constantin, Götz Pia, Koschler Marc, Kostova Joana, Macek Ana, Martin Mens Abigail, Namdar Khashayar, Popa Ioan, Satari Aileen, Schmidt Sydney, Töckelt Feri, Wiegele Roman, Klein Jan, Herrmann Thomas, Andreisek Gustav, Deniffel Dominik
---

# Feedback-based prostate mpMRI training platform

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A custom platform used in the study that enabled standardized entry of PI-RADSv2.1 scores, PI-QUALv2 quality scores, EPE grades, and lesion locations marked as a single T2 slice, with automatic recording of readout time. Cases were accessed via the institutional PACS using an anonymized list and standardized hanging protocol, and "Immediate feedback on answer correctness, cumulative performance, and graphical progress summaries was provided after each submission."

## Design Implications

### Context
#### Requirements
- Instructional videos on platform use and expert readouts of training cases provided before study start
- Embedded references (PI-QUALv2 publication, EPE grading graphic, PI-RADSv2.1 educational resources) accessible throughout interpretation
#### Constraints
- The article states the learning platform may not fully replicate real-world clinical complexity

### Target Learners
- radiology trainees
- urology residents

### Learning Goals
- prostate mpMRI interpretation skills across classification, image quality, staging, and readout speed

### Claims
- [Prostate Mpmri Learning Plateau 69 75 Cases](../claims/prostate-mpmri-learning-plateau-69-75-cases.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prepare** (Orient): [Demonstration](../elements/demonstration.md). Watch instructional videos on the platform and expert readouts of training cases before starting.
2. **Read case** (Practice): [Case-Based Learning](../elements/case-based-learning.md). Open the next anonymized training case via PACS and interpret the mpMRI with embedded references at hand.
3. **Enter scores** (Submit): [Submission](../elements/submission.md). Record PI-RADSv2.1 scores, PI-QUALv2 quality scores, EPE grades, and lesion locations in the standardized entry form.
4. **Check feedback** (Correct): [Immediate Feedback](../elements/immediate-feedback.md). Receive feedback on answer correctness plus cumulative performance and graphical progress summaries after each submission.

## Principles Applied
- [Immediate Feedback](../principles/immediate-feedback.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Stegarescu Pavel, Burian Egon, Lutz Amelie, Perlis Nathan, Grosse Ulrich, Avramovic Nemanja, Benev Stoyan, Bolz Constantin, Götz Pia, Koschler Marc, Kostova Joana, Macek Ana, Martin Mens Abigail, Namdar Khashayar, Popa Ioan, Satari Aileen, Schmidt Sydney, Töckelt Feri, Wiegele Roman, Klein Jan, Herrmann Thomas, Andreisek Gustav, Deniffel Dominik. (2025). Prostate MRI learning curves: establishing training benchmarks for radiology and urology trainees. European Radiology. https://doi.org/10.1007/s00330-025-12177-w
