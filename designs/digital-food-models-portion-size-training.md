---
type: design
id: digital-food-models-portion-size-training
title: Integrate combined 2-D and interactive 3-D digital food models into dietetic training, with tailored support for students who struggle across formats
description: The article proposes a pedagogical framework in which standardized 2-D food images and interactive, zoomable 3-D food models are embedded in an online platform and used for repeated portion size estimation practice in...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: ho-dang-khanh-ngan-2022
    resource: "https://doi.org/10.3390/nu14163313"
    title: "Ho Dang Khanh Ngan, Lee Yu-Chieh, Chiu Wan-Chun, Shen Yi-Ta, Yao Chih-Yuan, Chu Hung-Kuo, Chu Wei-Ta, Le Nguyen Quoc Khanh, Nguyen Hung Trong, Su Hsiu-Yueh, Chang Jung-Su. (2022). COVID-19 and Virtual Nutrition: A Pilot Study of Integrating Digital Food Models for Interactive Portion Size Education. Nutrients 14(16):3313. https://doi.org/10.3390/nu14163313"
    author: Ho Dang Khanh Ngan, Lee Yu-Chieh, Chiu Wan-Chun, Shen Yi-Ta, Yao Chih-Yuan, Chu Hung-Kuo, Chu Wei-Ta, Le Nguyen Quoc Khanh, Nguyen Hung Trong, Su Hsiu-Yueh, Chang Jung-Su
---

# Integrate combined 2-D and interactive 3-D digital food models into dietetic training, with tailored support for students who struggle across formats

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The article proposes a pedagogical framework in which standardized 2-D food images and interactive, zoomable 3-D food models are embedded in an online platform and used for repeated portion size estimation practice inside a formal dietetic practicum. The authors report that "82% of students supported the educational integration of digital food models into the formal NP course" and that repeated training raised quantification accuracy to 42.9%. They conclude that "a tailored training program may be needed to master digital food viewing skills using 2-D and 3-D models."

## Design Implications

### Context
#### Requirements
- Access to an online platform that supports both 2-D image display and rotatable, resizable 3-D models (the article used Sketchfab and LimeSurvey)
- 3-D food models constructed via photogrammetry from standardized 360° videos and 2-D images with fiducial markers as size reference
- Training in operating the 3-D zoom/rotate functions to prevent portion distortion
#### Constraints
- Constructing high-quality 3-D food models with Agisoft Metashape is time-consuming and labor-intensive (2–8 h per model in this study)
- Photogrammetry struggles with translucent, white, or textureless foods and shiny or transparent containers
- 3-D models did not improve vegetable estimation accuracy
- Pilot evidence from a single cohort of 65 second-year students with no sample size calculation

### Target Learners
- undergraduate dietetic students

### Learning Goals
- food identification from digital images
- food portion size quantification
- estimated total calories of meal sets

### Claims
- [Semester2 Digital Food Viewing Improvement](../claims/semester2-digital-food-viewing-improvement.md) [+M]
- [3D Models Aid Unequal Performers Vegetables Condiments](../claims/3d-models-aid-unequal-performers-vegetables-condiments.md) [+M]
- [Student Receptiveness Digital Food Models](../claims/student-receptiveness-digital-food-models.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Digital food models** (access models): [Digital Tools](../elements/digital-tools.md). Students view standardized 2-D food images and interactive, zoomable 3-D food models embedded in the online platform.
2. **Tool-operation training** (scaffold operation): [Provide guidance](../elements/provide-guidance.md). Students are trained to operate the 3-D zoom/rotate functions so portion distortion is prevented.
3. **Repeated estimation practice** (practice): [Drill & Practice](../elements/drill-practice.md). Students repeatedly estimate food portion sizes using the 2-D and 3-D models inside the formal dietetic practicum.
4. **Accuracy check** (assess): [Assess performance](../elements/assess-performance.md). Students' portion size quantification accuracy is measured after the repeated training.
5. **Tailored support** (remediate): no wiki element named. Students who struggle across formats receive a tailored training program to master digital food viewing skills.

## Related Designs
- 

## Examples
-

## Key Sources
- Ho Dang Khanh Ngan, Lee Yu-Chieh, Chiu Wan-Chun, Shen Yi-Ta, Yao Chih-Yuan, Chu Hung-Kuo, Chu Wei-Ta, Le Nguyen Quoc Khanh, Nguyen Hung Trong, Su Hsiu-Yueh, Chang Jung-Su. (2022). COVID-19 and Virtual Nutrition: A Pilot Study of Integrating Digital Food Models for Interactive Portion Size Education. Nutrients 14(16):3313. https://doi.org/10.3390/nu14163313
