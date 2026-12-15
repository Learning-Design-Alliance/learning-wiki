---
type: design
id: phys2150-photovoltaics-cure-element
title: "PHYS 2150 photovoltaics CURE: a three-phase, in-person experimental physics CURE partnered with a national laboratory"
description: "PHYS 2150: Experimental Physics 2 is a one-credit, second-year lab course at CU-Boulder transformed from a traditional prescriptive modern physics lab into a CURE in which students investigate how temperature and illu..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: rachael-l-merritt-and-h-j-lewandowski-2026
    resource: "https://arxiv.org/abs/2609.24715"
    title: "Rachael L. Merritt and H. J. Lewandowski. (2026). Design and Initial Evaluation of a Photovoltaics-focused Course-based Undergraduate Research Experience in Physics. https://arxiv.org/abs/2609.24715"
    author: Rachael L. Merritt and H. J. Lewandowski
---

# PHYS 2150 photovoltaics CURE: a three-phase, in-person experimental physics CURE partnered with a national laboratory

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 2 studies (1 associational, 1 qualitative), `q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
PHYS 2150: Experimental Physics 2 is a one-credit, second-year lab course at CU-Boulder transformed from a traditional prescriptive modern physics lab into a CURE in which students investigate how temperature and illumination wavelength affect the external quantum efficiency of metal-halide perovskite solar cells. The course runs in three roughly semester-third phases (Research Onboarding, Data Collection and analysis, Investigating Team Project Question), structured around a course-level research question set with a science mentor and team-level questions students generate from the aggregated class dataset. The article states that "the course emphasizes the practice of generating new questions from existing data, which is a common approach in many areas of physics and astronomy." Students use custom-built J-V and EQE apparatus, weekly Colab notebooks, and teamwork norms, serving roughly 200 students per academic year.

## Design Implications

### Context
#### Requirements
- A science mentor, defined as an active researcher in the CURE's domain who collaborates with the instructional team and students, provides scientific direction, and supplies materials such as experimental samples and analysis tools
- Equipment and materials accessible within existing departmental resources, scalable to all enrolled students, and supportable across semesters without substantial modification
#### Constraints
- The project design required that student participation be necessary rather than tasks automatable or better done by another research team
- The parameter space (wavelength, temperature, fabrication method) was too large for the partner lab to explore in reasonable time, making large student contribution critical and not artificial

### Target Learners
- second-year undergraduate physics, astrophysics, and engineering physics majors

### Learning Goals
- designing and executing an experimental plan
- using Python for basic experimental data analysis
- iterating on proposals and experimental design based on feedback
- working collaboratively on a shared research question

### Claims

- [Pv Cure Students Report All Five Components](../claims/pv-cure-students-report-all-five-components.md) [+M]
- [All three lab courses show negative or neutral pre-to-post E-CLASS shifts, with no positive shifts](../claims/negative-neutral-pre-post-eclass-shifts.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Research Onboarding** (onboard): [Research](../elements/research.md). Students enter the research through a course-level research question set with a science mentor.
2. **Data Collection and analysis** (collect & analyze): [Data Analysis](../elements/data-analysis.md). Students collect J-V and EQE measurements with custom-built apparatus and analyze them in weekly Colab notebooks.
3. **Investigating Team Project Question** (investigate): [Question Formulation](../elements/question-formulation.md). Teams generate their own project questions from the aggregated class dataset and investigate them.

## Related Designs

- [Split-semester CURE design: traditional instruction first half, authentic research investigation second half](split-semester-cure-lecture-then-research.md)

## Examples
-

## Key Sources
- Rachael L. Merritt and H. J. Lewandowski. (2026). Design and Initial Evaluation of a Photovoltaics-focused Course-based Undergraduate Research Experience in Physics. https://arxiv.org/abs/2609.24715
