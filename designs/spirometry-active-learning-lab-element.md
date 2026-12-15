---
type: design
id: spirometry-active-learning-lab-element
title: Spirometry-based respiratory physiology lab with data acquisition device and assigned group roles
description: A redesigned laboratory curriculum in which students generate and analyze their own respiratory physiology data using a data acquisition device connected to a spirometry apparatus.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-02
sources:
  - id: alex-m-wolf-2015
    resource: "http://dx.doi.org/10.5430/jct.v4n1p19"
    title: "Alex M. Wolf, Carlos Liachovitzky & Abass S. Abdullahi. (2015). Active Learning Improves Student Performance in a Respiratory Physiology Lab. Journal of Curriculum and Teaching, 4(1). http://dx.doi.org/10.5430/jct.v4n1p19"
    author: "Alex M. Wolf, Carlos Liachovitzky & Abass S. Abdullahi"
---

# Spirometry-based respiratory physiology lab with data acquisition device and assigned group roles

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (2 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A redesigned laboratory curriculum in which students generate and analyze their own respiratory physiology data using a data acquisition device connected to a spirometry apparatus. As the article describes it, "The device takes analog input from a modified spirometry apparatus and digitizes it for display and analysis", showing a real-time trace as students breathe. Students work in groups of four with assigned roles (reader, operator, housekeeper, subject) to promote collaborative learning, and activities include measuring respiratory volumes, FEV1, and simulating obstructive and restrictive diseases.

## Design Implications

### Context
#### Requirements
- Groups of four students assigned to a station with the data acquisition system, each with an assigned task
- A data acquisition device connected to a modified spirometry apparatus with real-time display
#### Constraints
- The modification did not significantly improve performance on the volume-pressure-airflow concept, which the authors say requires abstract fluid-dynamics understanding such as Boyle's Law

### Target Learners
- Community college students in second-semester Anatomy & Physiology preparing for Allied Health fields, primarily Nursing

### Learning Goals
- Understanding respiratory volumes and pulmonary function
- Understanding hallmarks of obstructive and restrictive respiratory diseases
- Confidence using data acquisition and clinical-style technology
- Collaborative group work skills

### Claims
- [Spirometry Lab Improves Respiratory Volumes Performance](../claims/spirometry-lab-improves-respiratory-volumes-performance.md) [+M]
- [Spirometry Lab Improves Respiratory Disease Performance](../claims/spirometry-lab-improves-respiratory-disease-performance.md) [+M]
- [Spirometry Lab No Significant Gain Volume Pressure](../claims/spirometry-lab-no-significant-gain-volume-pressure.md) [~M]

## Patterns Used
- [Real-Time Data Representation](../patterns/real-time-data-representation.md): students' own breathing is captured live by the data acquisition device and displayed as a real-time spirometry trace, so they link the respiratory phenomenon to its canonical graphical representation while measuring volumes and disease signatures

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Group role assignment** (structure collaboration): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Join a four-student station group and take up an assigned task as reader, operator, housekeeper, or subject.
2. **Live breathing capture** (generate data): no wiki element named. Breathe into the modified spirometry apparatus while the data acquisition device digitizes the signal into a real-time trace.
3. **Volume measurement** (analyze): [Data Analysis](../elements/data-analysis.md). Measure respiratory volumes and FEV1 from their own captured traces.
4. **Disease simulation** (simulate): [Simulation](../elements/simulation.md). Simulate obstructive and restrictive diseases and observe their signatures on the trace.

## Principles Applied
- [Collaborative Learning](../principles/collaborative-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Alex M. Wolf, Carlos Liachovitzky & Abass S. Abdullahi. (2015). Active Learning Improves Student Performance in a Respiratory Physiology Lab. Journal of Curriculum and Teaching, 4(1). http://dx.doi.org/10.5430/jct.v4n1p19
