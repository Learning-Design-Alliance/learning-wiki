---
type: design
id: med-ed-common-diseases-android-app
title: Android mobile application for teaching common diseases to medical interns (education, examinations and reporting)
description: "The article describes an Android application developed in Java within Android Studio, with content served from an ASP.NET MVC server using C#, HTML and an MS SQL database, connected \"through two-way encryption\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: niromand-elham-2024
    resource: "https://doi.org/10.1186/s12909-023-05023-4"
    title: "niromand Elham, Mansoory Meysam Siyah, Ramezani Ghobad, Khazaei Mohammad Rasool. (2024). Design, implementation and evaluation of e-learning program for common diseases to smartphone-based medical students: at a developing university. BMC Medical Education. https://doi.org/10.1186/s12909-023-05023-4"
    author: niromand Elham, Mansoory Meysam Siyah, Ramezani Ghobad, Khazaei Mohammad Rasool
---

# Android mobile application for teaching common diseases to medical interns (education, examinations and reporting)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes an Android application developed in Java within Android Studio, with content served from an ASP.NET MVC server using C#, HTML and an MS SQL database, connected "through two-way encryption". Its education section was "organized into eight general chapters, encompassing topics like COVID, Cardiology, Pediatrics, Pulmonology, Psychiatry, Orthopedics, Obstetrics & Gynecology, and Diabetes" with text and video content, multiple-choice exams scored immediately, a Report section for historical results, and a web-based management panel for uploading or modifying content.

## Design Implications

### Context
#### Requirements
- Android platform and a server delivering content through two-way encryption; instructor-validated educational videos
#### Constraints
- Content production was limited to 15 common diseases due to financial and time constraints

### Target Learners
- medical interns and trainees at a medical university

### Learning Goals
- diagnosis and management of common diseases across eight medical topic areas

### Claims
- [Mobile App Interns Higher Exam Scores Three Topics](../claims/mobile-app-interns-higher-exam-scores-three-topics.md) [+M]
- [Positive Student Evaluation Med App Five Domains](../claims/positive-student-evaluation-med-app-five-domains.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Study chapter content** (instruct): no wiki element named. Study text and video lessons organized into eight disease-topic chapters in the app's education section.
2. **Take multiple-choice exams** (assess): [Quizzes](../elements/quizzes.md). Answer multiple-choice exam questions that are scored on the spot.
3. **Review results history** (track progress): no wiki element named. Check their historical exam results in the Report section to monitor progress over time.

## Related Designs
- 

## Examples
-

## Key Sources
- niromand Elham, Mansoory Meysam Siyah, Ramezani Ghobad, Khazaei Mohammad Rasool. (2024). Design, implementation and evaluation of e-learning program for common diseases to smartphone-based medical students: at a developing university. BMC Medical Education. https://doi.org/10.1186/s12909-023-05023-4
