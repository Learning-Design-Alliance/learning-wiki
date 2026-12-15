---
type: design
id: clinic-elearning-moodle-clinical-research-module
title: "CLINIC E-LEARNING: a Moodle-based learning management system for a 9-hour clinical research module"
description: "CLINIC E-LEARNING is a learning management system developed on \"Moodle platform Version 3.2\" to deliver a 9-hour module on the fundamentals of clinical research to final-year Pharm D students."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: balakrishnan-athira-2021
    resource: "https://doi.org/10.1371/journal.pone.0256814"
    title: "Balakrishnan Athira, Nair Sreedharan, Kunhikatta Vijayanarayana, Rashid Muhammed, Unnikrishnan M. K., Jagannatha P. S., Chandran Viji P., Khera Kanav, Thunga Girish. (2021). Effectiveness of blended learning in pharmacy education: An experimental study using clinical research modules. PLoS ONE. https://doi.org/10.1371/journal.pone.0256814"
    author: Balakrishnan Athira, Nair Sreedharan, Kunhikatta Vijayanarayana, Rashid Muhammed, Unnikrishnan M. K., Jagannatha P. S., Chandran Viji P., Khera Kanav, Thunga Girish
---

# CLINIC E-LEARNING: a Moodle-based learning management system for a 9-hour clinical research module

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
CLINIC E-LEARNING is a learning management system developed on "Moodle platform Version 3.2" to deliver a 9-hour module on the fundamentals of clinical research to final-year Pharm D students. "CLINIC E-LEARNING contained five chapters as described above, and each chapter had pre-and post-test, case study questions, case study for references, important links and files, simulated forms, assignments and feedback forms." Access was restricted to eligible participants via login id and password, and the same audiovisual slides served the DT, WEL and BL arms.

## Design Implications

### Context
#### Requirements
- Students sign up and log in to the web page to access the learning materials
- Contents in each chapter verified by experts from relevant areas
#### Constraints
- Additional case studies and simulated forms were available only to WEL students; BL students could not access them on the website
- The study did not assess how many times students logged in or how long they spent viewing materials

### Target Learners
- final year Pharm D students

### Learning Goals
- fundamentals of clinical research, including starting a clinical trial, randomization, informed consent, case report forms and adverse drug reaction reporting

### Claims

- [Blended learning produced higher total knowledge scores than didactic teaching and web-based e-learning in a clinical research module](../claims/bl-higher-knowledge-score-than-dt-wel.md) [+W]

## Patterns Used
- [Blended Learning](../patterns/blended-learning.md): delivering the 9-hour clinical research module as a blend that pairs in-person didactic teaching with the online Moodle chapters, pre/post tests, case studies and assignments

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Log in** (access): [Learning Management Systems](../elements/learning-management-systems.md). Sign up and log in to the Moodle site to reach the module materials.
2. **Pre-test** (baseline check): [Assess performance](../elements/assess-performance.md). Take the pre-test that opens each chapter.
3. **Chapter content** (present): no wiki element named. Study the chapter's audiovisual slides, links and files.
4. **Case studies** (apply): [Case Study](../elements/case-study.md). Answer the chapter's case study questions and consult the reference cases.
5. **Simulated forms** (practice): [Simulation](../elements/simulation.md). Complete the chapter's simulated forms.
6. **Assignments and feedback** (submit): [Submission](../elements/submission.md). Submit assignments and fill in the feedback forms.
7. **Post-test** (mastery check): [Summative Assessment](../elements/summative-assessment.md). Take the post-test that closes each chapter.

## Related Designs

- [Two interactive e-learning modules: DPR interpretation and a virtual dental clinic for communication skills](dpr-vdc-interactive-elearning-modules.md)
- [Moodle-based BPHS training platform with blended case-study delivery](moodle-bphs-blended-training-platform.md)
- [Web-based self-study modules for self-care and nonprescription drug topics](self-care-web-based-self-study-modules-pharmacy.md)

## Examples
-

## Key Sources
- Balakrishnan Athira, Nair Sreedharan, Kunhikatta Vijayanarayana, Rashid Muhammed, Unnikrishnan M. K., Jagannatha P. S., Chandran Viji P., Khera Kanav, Thunga Girish. (2021). Effectiveness of blended learning in pharmacy education: An experimental study using clinical research modules. PLoS ONE. https://doi.org/10.1371/journal.pone.0256814
