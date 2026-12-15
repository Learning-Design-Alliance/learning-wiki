---
type: design
id: open-ended-arduino-lab-design-pattern
title: Open-ended lab design with loosely specified guidelines, student-built apparatus, and rotating group roles
description: "This pattern organises an undergraduate physics lab around student decision-making: students design their own apparatus from Arduino and smartphone components, decide measurement strategies, and edit both data-acquisi..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: eugenio-tufino-and-giovanni-organtini-2023
    resource: "https://colab.research.google.com/drive/1rZ22a6lF51BhB_GM8m7z7sVkdwhAnnEX?usp=sharing"
    title: "Eugenio Tufino and Giovanni Organtini. (2023). Evaluation of the effectiveness of an introductory mechanics Lab with Arduino and smartphone. https://colab.research.google.com/drive/1rZ22a6lF51BhB_GM8m7z7sVkdwhAnnEX?usp=sharing"
    author: Eugenio Tufino and Giovanni Organtini
---

# Open-ended lab design with loosely specified guidelines, student-built apparatus, and rotating group roles

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
This pattern organises an undergraduate physics lab around student decision-making: students design their own apparatus from Arduino and smartphone components, decide measurement strategies, and edit both data-acquisition and analysis code. Pre-session documents give "general guidelines about each lab activity" and were "designed so as not to specify too many details, not following a step -by-step recipe format , leaving room for student creativity and initiative". Groups of three or four students are formed without self-selection, and role rotation per session is recommended so each member takes on different roles.

## Design Implications

### Context
#### Requirements
- Students need prior programming experience; a prior C programming course meant a two-hour session sufficed for Arduino-specific statements.
- Each group should rotate roles for each experimental session so every member takes on different roles.
#### Constraints
- Students purchase their own affordable kit (Arduino UNO, breadboard, cables, ultrasonic and temperature sensor).
- Spontaneous group formation was not allowed, which per student feedback produced imbalanced groups perceived as detrimental, especially by female students.

### Target Learners
- first-year undergraduate physics students

### Learning Goals
- designing experimental apparatus and measurement strategies
- data analysis with Python and Bayesian reasoning
- teamwork and communication in lab groups

### Claims
- [Arduino Lab No Eclass Deterioration](../claims/arduino-lab-no-eclass-deterioration.md) [+M]
- [No Exam Score Difference Arduino Vs Traditional Sections](../claims/no-exam-score-difference-arduino-vs-traditional-sections.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-session guidelines** (orient): no wiki element named. Read loosely specified pre-session documents that frame each lab activity without a step-by-step recipe.
2. **Assigned groups, rotating roles** (organize): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Join an assigned group of three or four and take on a different role each experimental session.
3. **Apparatus and strategy design** (decide): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Design their own apparatus from Arduino and smartphone components and decide their measurement strategies.
4. **Data acquisition** (measure): [Experimentation](../elements/experimentation.md). Edit the data-acquisition code and carry out the measurements with their self-built apparatus.
5. **Data analysis** (interpret): [Data Analysis](../elements/data-analysis.md). Analyze their collected measurements using Python and Bayesian reasoning.

## Related Designs
- 

## Examples
-

## Key Sources
- Eugenio Tufino and Giovanni Organtini. (2023). Evaluation of the effectiveness of an introductory mechanics Lab with Arduino and smartphone. https://colab.research.google.com/drive/1rZ22a6lF51BhB_GM8m7z7sVkdwhAnnEX?usp=sharing
