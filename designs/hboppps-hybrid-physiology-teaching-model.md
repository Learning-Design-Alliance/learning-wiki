---
type: design
id: hboppps-hybrid-physiology-teaching-model
title: HBOPPPS hybrid teaching model with online resource library for Physiology at Harbin Medical University
description: HBOPPPS is a hybrid teaching method introduced in 2019 that incorporates online instructional techniques into the offline BOPPPS framework (Bridge-in, Objective, Pre-assessment, Participatory learning, Post-assessment...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: wang-xiaoran-2024
    resource: "https://doi.org/10.1186/s12909-024-05745-z"
    title: "Wang Xiaoran, Liu Jiangheng, Jia Shuwei, Hou Chunmei, Jiao Runsheng, Yan Yan, Ma Tengchuang, Zhang Ying, Liu Yanyan, Wen Haixia, Wang Yu-Feng, Zhu Hui, Liu Xiao-Yu. (2024). Hybrid teaching after COVID-19: advantages, challenges and optimization strategies. BMC Medical Education. https://doi.org/10.1186/s12909-024-05745-z"
    author: Wang Xiaoran, Liu Jiangheng, Jia Shuwei, Hou Chunmei, Jiao Runsheng, Yan Yan, Ma Tengchuang, Zhang Ying, Liu Yanyan, Wen Haixia, Wang Yu-Feng, Zhu Hui, Liu Xiao-Yu
---

# HBOPPPS hybrid teaching model with online resource library for Physiology at Harbin Medical University

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
HBOPPPS is a hybrid teaching method introduced in 2019 that incorporates online instructional techniques into the offline BOPPPS framework (Bridge-in, Objective, Pre-assessment, Participatory learning, Post-assessment, Summary). The team built an online resource set including "course-associated micro-lecture videos (85 in total, 5 ∼ 10 min/video)", science stories, lectures by renowned doctors, virtual simulation experiments and chapter tests. Pre-class course guidance was delivered through the "Xuexi Tong" mobile application, with in-class interactive elements such as sign-in procedures, multi-choice questions and task allocation.

## Design Implications

### Context
#### Requirements
- An established offline BOPPPS teaching model
- An online learning resource library and a mobile application for course guidance and interaction
#### Constraints
- Implemented for Physiology teaching at Harbin Medical University among undergraduate medical students

### Target Learners
- Undergraduate medical students in Pharmacy, Clinical Pharmacy, Basic Medicine and Clinical Medicine programs

### Learning Goals
- Understanding healthy human body functions in Physiology, linking preclinical and clinical courses

### Claims
- 

## Patterns Used
- [BOPPPS (Bridge-In, Objectives, Pre-Assessment, Participatory Learning, Post-Assessment, Summary)](../patterns/boppps.md): structures each Physiology lesson as the six-phase BOPPPS loop (bridge-in, objectives, pre-assessment, participatory learning, post-assessment, summary), with in-class sign-in, multiple-choice questions and task allocation
- [Blended Learning](../patterns/blended-learning.md): splits the course between modes: pre-class guidance, micro-lecture videos, science stories and chapter tests run online via the resource library and Xuexi Tong app, while in-person class time is spent on interactive participatory work

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class guidance** (Orient and deliver content): [Pre-Class Video/Lecture](../elements/pre-class-videolecture.md). Receive course guidance and watch micro-lecture videos online through the Xuexi Tong app before class.
2. **Bridge-in** (Capture interest): no wiki element named. Open each Physiology lesson with the BOPPPS bridge-in step.
3. **Objectives** (Set goals): no wiki element named. Frame the lesson around understanding healthy human body functions and linking course stages.
4. **Pre-assessment** (Check starting knowledge): no wiki element named. Probe learners' entering understanding with in-class multiple-choice questions.
5. **Participatory learning** (Active practice): [In-Class Activities](../elements/in-class-activities.md). Spend in-person class time on interactive participatory work with allocated tasks.
6. **Post-assessment** (Test learning): [Practice Testing](../elements/practice-testing.md). Complete chapter tests and virtual simulation experiments online after class.
7. **Summary** (Consolidate): no wiki element named. Close the six-phase BOPPPS loop with a summary of the lesson.

## Related Designs

- Mastery Learning
- [\"B + BOPPPS\": blended online-offline teaching organized around six objective-driven modules](b-boppps-blended-teaching-model.md)

## Examples
-

## Key Sources
- Wang Xiaoran, Liu Jiangheng, Jia Shuwei, Hou Chunmei, Jiao Runsheng, Yan Yan, Ma Tengchuang, Zhang Ying, Liu Yanyan, Wen Haixia, Wang Yu-Feng, Zhu Hui, Liu Xiao-Yu. (2024). Hybrid teaching after COVID-19: advantages, challenges and optimization strategies. BMC Medical Education. https://doi.org/10.1186/s12909-024-05745-z
