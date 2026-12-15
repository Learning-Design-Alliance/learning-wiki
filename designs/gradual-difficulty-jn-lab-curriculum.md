---
type: design
id: gradual-difficulty-jn-lab-curriculum
title: Gradual-difficulty Jupyter Notebook curriculum combining in-person introductory sessions with asynchronous application notebooks
description: "The intervention's instructional pattern is a graded sequence of Jupyter Notebooks: four introductory JNs taught in two three-hour in-person lab sessions covering basics through scientific libraries, linear fits, χ²,..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: eugenio-tufino-2023
    resource: "https://github.com/etufino/Jupyter-Notebooks-in-Lab-Course-Uni-Potsdam"
    title: "Eugenio Tufino, Stefano Oss, and Micol Alemani. (2023). Integrating Python data analysis in an existing introductory laboratory course. https://github.com/etufino/Jupyter-Notebooks-in-Lab-Course-Uni-Potsdam"
    author: Eugenio Tufino, Stefano Oss, and Micol Alemani
---

# Gradual-difficulty Jupyter Notebook curriculum combining in-person introductory sessions with asynchronous application notebooks

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The intervention's instructional pattern is a graded sequence of Jupyter Notebooks: four introductory JNs taught in two three-hour in-person lab sessions covering basics through scientific libraries, linear fits, χ², r² and histograms; five application JNs (e.g. sunspot moving averages, pendulum histograms, atmospheric CO2 data) and two data-import technique JNs for asynchronous independent work. The authors describe "a gradual increase in difficulty, from the basics of programming... to more advanced data-handling and analysis techniques", designed so no prior coding experience was required and building on existing graphical-analysis and uncertainty instruction.

## Design Implications

### Context
#### Requirements
- No prior coding experience required of students; activities build on existing course content on graphical analysis and measurement uncertainties
#### Constraints
- Due to privacy constraints in Germany, cloud platforms like Google Colab could not be fully exploited; the course worked within the Anaconda environment

### Target Learners
- first-year undergraduate physics majors in an introductory laboratory course

### Learning Goals
- Python data analysis and programming fundamentals
- graphical analysis and treatment of measurement uncertainties

### Claims
- [Python Jn Group Adoption First Semester](../claims/python-jn-group-adoption-first-semester.md) [+M]
- [Second Semester Python Skill Retention](../claims/second-semester-python-skill-retention.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **In-person introductory labs** (teach basics): [Guided Practice](../elements/guided-practice.md). Teach four introductory Jupyter Notebooks across two three-hour lab sessions, moving from programming basics through scientific libraries, linear fits, χ², r² and histograms.
2. **Asynchronous application notebooks** (apply independently): [Data Analysis](../elements/data-analysis.md). Have students independently analyze real datasets in five application notebooks, e.g. sunspot moving averages, pendulum histograms and atmospheric CO2 data.
3. **Data-import technique notebooks** (extend techniques): [Practice](../elements/practice.md). Have students work on their own through two notebooks on data-import techniques.

## Related Designs

- [Computational thinking tasks using Jupyter Notebooks in the physics laboratory](ct-jupyter-notebook-physics-lab-element.md)
- [Upper-level laboratory course design combining small enrollment, extended lab time, precision experiments, a self-paced Python curve-fitting module, and grade weight on uncertainty skills](phys359-uncertainty-course-design-pattern.md)
- [Scaffolded lab curriculum that staggers learning outcomes and gradually reduces instructional guidance](scaffolded-lab-curriculum-staggered-outcomes.md)
- [Scaffolded progressive notebook sequence moving from foundational physics to authentic data-analysis workflows](gw-explorer-scaffolded-notebook-progression.md)

## Examples
-

## Key Sources
- Eugenio Tufino, Stefano Oss, and Micol Alemani. (2023). Integrating Python data analysis in an existing introductory laboratory course. https://github.com/etufino/Jupyter-Notebooks-in-Lab-Course-Uni-Potsdam
