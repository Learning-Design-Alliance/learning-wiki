---
type: design
id: isu-astroparticle-course-lab-setups
title: "Offline course 'Introduction to experimental astroparticle physics' with lectures, seminars and three laboratory setups"
description: "ISU developed a regular course 'Introduction to experimental astroparticle physics' for bachelor and master students, including lectures, practical and laboratory works."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: pavel-bezyazeekov-2021
    resource: "https://arxiv.org/abs/1906.10594"
    title: "Pavel Bezyazeekov, Igor Bychkov, Nikolay Budnev, Daria Chernykh, Yulia Kazarina, Dmitriy Kostunin, Alexander Kryukov, Roman Monkhoev, Alexey Shigarov, and Dmitriy Shipilov. (2021). Towards the Baikal Open Laboratory in Astroparticle Physics. https://arxiv.org/abs/1906.10594"
    author: Pavel Bezyazeekov, Igor Bychkov, Nikolay Budnev, Daria Chernykh, Yulia Kazarina, Dmitriy Kostunin, Alexander Kryukov, Roman Monkhoev, Alexey Shigarov, and Dmitriy Shipilov
---

# Offline course 'Introduction to experimental astroparticle physics' with lectures, seminars and three laboratory setups

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
ISU developed a regular course 'Introduction to experimental astroparticle physics' for bachelor and master students, including lectures, practical and laboratory works. The theoretical part consists of about ten lectures on ultra-high-energy cosmic rays, detection methods, and gamma- and neutrino astronomy; seminars introduce C/C++ and Python and the analysis frameworks ROOT, numpy, scipy and matplotlib. Three laboratory setups were developed to familiarize students with astrophysics detectors, on which students perform measurements and analyze and interpret data.

## Design Implications

### Context
#### Requirements
- Access to the three custom laboratory setups and to the analysis frameworks taught in seminars (ROOT, numpy, scipy, matplotlib)
#### Constraints
- Course materials and interactive parts are planned to be incorporated into astroparticle.online

### Target Learners
- bachelor and master students at Irkutsk State University

### Learning Goals
- understanding cosmic-ray and gamma/neutrino detection methods
- modern data analysis skills in C/C++ and Python

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lectures** (present theory): [Conceptual Overviews](../elements/conceptual-overviews.md). Attend about ten lectures building the theoretical part on ultra-high-energy cosmic rays, detection methods, and gamma- and neutrino astronomy.
2. **Seminars** (introduce tools): no wiki element named. Get introduced to C/C++ and Python and the analysis frameworks ROOT, numpy, scipy and matplotlib.
3. **Laboratory measurements** (hands-on measurement): [Experimentation](../elements/experimentation.md). Work with the three laboratory setups to become familiar with astrophysics detectors and perform measurements on them.
4. **Data analysis** (analyze and interpret): [Data Analysis](../elements/data-analysis.md). Analyze and interpret the data taken from the laboratory measurements.

## Related Designs
- 

## Examples
-

## Key Sources
- Pavel Bezyazeekov, Igor Bychkov, Nikolay Budnev, Daria Chernykh, Yulia Kazarina, Dmitriy Kostunin, Alexander Kryukov, Roman Monkhoev, Alexey Shigarov, and Dmitriy Shipilov. (2021). Towards the Baikal Open Laboratory in Astroparticle Physics. https://arxiv.org/abs/1906.10594
