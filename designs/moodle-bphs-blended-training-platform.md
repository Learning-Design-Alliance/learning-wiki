---
type: design
id: moodle-bphs-blended-training-platform
title: Moodle-based BPHS training platform with blended case-study delivery
description: A Web-based training platform built on Moodle delivered three BPHS course modules — hypertension management, health records management, and vaccination — each combining theoretical learning with case studies.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-02
sources:
  - id: zhan-x-2017
    resource: "https://doi.org/10.2196/jmir.6453"
    title: "Zhan X, Zhang Z, Sun F, Liu Q, Peng W, Zhang H, Yan W. (2017). Effects of Improving Primary Health Care Workers' Knowledge About Public Health Services in Rural China: A Comparative Study of Blended Learning and Pure E-Learning. Journal of Medical Internet Research. https://doi.org/10.2196/jmir.6453"
    author: Zhan X, Zhang Z, Sun F, Liu Q, Peng W, Zhang H, Yan W
---

# Moodle-based BPHS training platform with blended case-study delivery

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
A Web-based training platform built on Moodle delivered three BPHS course modules — hypertension management, health records management, and vaccination — each combining theoretical learning with case studies. The experimental group "received theoretical knowledge on the training platform and the cases delivered through the face-to-face method," while the control group received both components online. Materials included PowerPoint slides with inserted questions, synchronous audio explanation, video case sessions, and discussion forums.

## Design Implications

### Context
#### Requirements
- Trainees need Internet access and basic computer skills; the study excluded PHCWs who "lack the basic computer skills, or lack of an Internet connection."
#### Constraints
- The article lists technical difficulties "such as interrupted or limited Internet connection, poor computer literacy" as barriers to implementation among PHCWs.

### Target Learners
- Primary health care workers in township centers and village clinics in rural China

### Learning Goals
- Improve knowledge of basic public health services (hypertension management, health records management, vaccination)

### Claims

- [Blended and pure e-learning groups do not differ on perceived knowledge improvement, confidence, relevance, or willingness to repeat the training](../claims/no-group-differences-other-satisfaction-items.md) [~W]
- [Blended learning yields higher postcourse knowledge than pure e-learning for the hypertension-management module among rural Chinese primary health care workers](../claims/blended-beats-elearning-knowledge-hypertension-module.md) [+W]
- [Blended learning yields higher postcourse knowledge than pure e-learning for the vaccination module](../claims/blended-beats-elearning-knowledge-vaccination-module.md) [+W]
- [Blended learning yields higher postcourse knowledge than pure e-learning for the health-records-management module](../claims/blended-beats-elearning-knowledge-records-module.md) [+W]

## Patterns Used
- [Blended Learning](../patterns/blended-learning.md): assigning each module's theoretical component to the online Moodle platform (slides with questions, audio, video) and the case-study component to face-to-face delivery, so each mode carries the part it does best

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Online theory study** (present theory): [Conceptual Overviews](../elements/conceptual-overviews.md). Receive theoretical knowledge for each module through the Moodle platform's slides, synchronous audio, and video.
2. **Embedded questions** (check understanding): [Practice Testing](../elements/practice-testing.md). Answer questions inserted into the PowerPoint slides while studying the theoretical material.
3. **Face-to-face case study** (apply knowledge): [Case Study](../elements/case-study.md). Work through the module's case-study component delivered in person.
4. **Discussion forums** (discuss content): [Knowledge-Building Discourse](../elements/knowledge-building-discourse.md). Engage with video case sessions and discussion forums as part of the course materials.

## Related Designs

- [CLINIC E-LEARNING: a Moodle-based learning management system for a 9-hour clinical research module](clinic-elearning-moodle-clinical-research-module.md)

## Examples
-

## Key Sources
- Zhan X, Zhang Z, Sun F, Liu Q, Peng W, Zhang H, Yan W. (2017). Effects of Improving Primary Health Care Workers' Knowledge About Public Health Services in Rural China: A Comparative Study of Blended Learning and Pure E-Learning. Journal of Medical Internet Research. https://doi.org/10.2196/jmir.6453
