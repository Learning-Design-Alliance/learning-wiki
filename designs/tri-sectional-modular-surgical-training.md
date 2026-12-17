---
type: design
id: tri-sectional-modular-surgical-training
title: "Tri-sectional modular surgical training pattern: didactic and virtual training, intensive centralized dry- and wet-lab training, then supervised real-life procedural training"
description: "The SERGS pilot curriculum organizes training into three consecutive modules: a roughly 1-month in-house didactic and virtual training part, a 1-week intensive hands-on course at a dedicated training center, and about..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: rusch-peter-2017
    resource: "https://doi.org/10.1007/s00404-017-4612-5"
    title: "Rusch Peter, Kimmig Rainer, Lecuru Fabrice, Persson Jan, Ponce Jordi, Degueldre Michel, Verheijen René. (2017). The Society of European Robotic Gynaecological Surgery (SERGS) Pilot Curriculum for robot assisted gynecological surgery. Archives of Gynecology and Obstetrics. https://doi.org/10.1007/s00404-017-4612-5"
    author: Rusch Peter, Kimmig Rainer, Lecuru Fabrice, Persson Jan, Ponce Jordi, Degueldre Michel, Verheijen René
---

# Tri-sectional modular surgical training pattern: didactic and virtual training, intensive centralized dry- and wet-lab training, then supervised real-life procedural training

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The SERGS pilot curriculum organizes training into three consecutive modules: a roughly 1-month in-house didactic and virtual training part, a 1-week intensive hands-on course at a dedicated training center, and about 6 months of mentored in-house procedural training, followed by logbook and video-case assessment for certification. The article concludes that this "tri-sectional modular structure with a didactic part and a simulator- and expert-mentored stepwise procedural training in the dry- and wet-lab setting, followed by supervised performance under real-life-conditions in the operating room, proves feasible, acceptable and with good educational impact." It was modeled on the ERUS urology curriculum.

## Design Implications

### Context
#### Requirements
- Dedicated supervisors or proctors at the home center and access to a fully equipped training center for the intensive week
#### Constraints
- Virtual simulator access was limited at some home institutions, and structured assessment proved difficult to implement in practice

### Target Learners
- Certified gynecologists who are novices in robotic surgery

### Learning Goals
- Robot-assisted laparoscopic hysterectomy and pelvic lymphadenectomy skills

### Claims
- [Sergs Pilot Curriculum Feasible Face Validity](../claims/sergs-pilot-curriculum-feasible-face-validity.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): Teaching robot-assisted hysterectomy skills to novice robotic gynecologists by sequencing didactic/virtual pre-learning, intensive mentored dry- and wet-lab practice, logbook and video-case assessment, then ~6 months of supervised real OR procedures

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **In-house didactic & virtual training** (build foundations): [Simulation](../elements/simulation.md). Spends about a month on in-house didactic instruction and virtual simulator training at the home institution.
2. **Intensive dry- & wet-lab course** (hands-on mentoring): [Guided Practice](../elements/guided-practice.md). Attends a one-week intensive hands-on course of simulator- and expert-mentored stepwise procedural training at a dedicated training center.
3. **Mentored in-house procedural training** (supervised practice): [Whole-task performance](../elements/whole-task-performance.md). Performs the real procedure in the operating room under dedicated supervisors or proctors for about six months.
4. **Logbook & video-case certification** (certify competence): [Performance-Based Assessment](../elements/performance-based-assessment.md). Submits logbook and video cases of performed procedures for assessment to obtain certification.

## Related Designs

- [Two-day structured surgical skills workshop integrating didactic teaching, live demonstration, and supervised low-fidelity simulation](fthk-two-day-surgical-skills-workshop.md)

## Examples
-

## Key Sources
- Rusch Peter, Kimmig Rainer, Lecuru Fabrice, Persson Jan, Ponce Jordi, Degueldre Michel, Verheijen René. (2017). The Society of European Robotic Gynaecological Surgery (SERGS) Pilot Curriculum for robot assisted gynecological surgery. Archives of Gynecology and Obstetrics. https://doi.org/10.1007/s00404-017-4612-5
