---
type: design
id: detector-common-thread-experiment-stages
title: "Detector-as-common-thread course design: students progress through all stages of a real particle physics experiment"
description: This pattern organizes a multi-day laboratory course around one physical device that students carry through every stage of a real experiment.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-17
sources:
  - id: federico-izraelevitch-2016
    resource: "https://arxiv.org/abs/1611.06205"
    title: "Federico Izraelevitch. (2016). The Escaramujo Project: instrumentation courses during a road trip across the Americas. Proceeding of the 38th International Conference on High Energy Physics. https://arxiv.org/abs/1611.06205"
    author: Federico Izraelevitch
---

# Detector-as-common-thread course design: students progress through all stages of a real particle physics experiment

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
This pattern organizes a multi-day laboratory course around one physical device that students carry through every stage of a real experiment. The article states "the idea that governed the courses was that the students could plow through all the stages of a real Particle Physics experiment", from understanding the phenomenon and conceiving the setup, through design comprehension, fabrication, characterization and operating-parameter determination, to taking and analyzing data. The shared detector gives coherence to lectures, laboratory sessions and computer analysis classes.

## Design Implications

### Context
#### Requirements
- A functional, cost-effective detector that student groups can assemble and operate within the course duration
- Computer laboratory access for the data-analysis sessions
#### Constraints
- Depth of the analysis component "strongly depended on participants background in programming"
- Course length of 4 or 5 days, accommodating the host institution's academic schedule

### Target Learners
- advanced undergraduate and graduate STEM students

### Learning Goals
- understanding particle and cosmic ray physics
- radiation detection and instrumentation skills
- data acquisition and object-oriented data analysis (C++ and ROOT)

### Claims
- Escaramujo Eight Courses Hundred Students [+M]

## Patterns Used
- [Research-Integrated Teaching](../patterns/research-integrated-teaching.md): sequencing the course from taught foundations in lectures through guided laboratory and computer-analysis sessions to students independently running and analyzing data from a real particle physics experiment

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Foundations** (teach basics): [Conceptual Overviews](../elements/conceptual-overviews.md). Build understanding of particle and cosmic ray physics in lecture sessions.
2. **Conceive the setup** (orient): [Invention](../elements/invention.md). Have students understand the phenomenon and conceive the detector setup themselves.
3. **Design comprehension and fabrication** (guide building): [Guided Practice](../elements/guided-practice.md). Guide student groups through comprehending the detector design and assembling it in laboratory sessions.
4. **Characterization** (test parameters): [Experimentation](../elements/experimentation.md). Have students characterize the detector and determine its operating parameters.
5. **Data taking and analysis** (analyze data): [Data Analysis](../elements/data-analysis.md). Have students take data with the detector and analyze it in computer-analysis sessions.
6. **Independent run** (release): no wiki element named. Shift students to independently running and analyzing the real experiment.

## Related Designs

- [A single grating-feedback laser diode setup supporting multiple complementary high-resolution spectroscopy experiments for advanced undergraduates](single-diode-multi-spectroscopy-lab-sequence.md)
- [Integrated robotics course framework organizing a complete research workflow around one shared robot artifact](integrated-robotics-course-framework-shared-artifact.md)
- [A coherent oscillations-and-waves theme as the organizing framework of a first-year laboratory course](oscillations-waves-coherent-lab-theme.md)
- [Full-immersion residential inquiry school pattern: lessons, laboratories, peer sharing, seminars](full-immersion-residential-inquiry-school-pattern.md)

## Examples
-

## Key Sources
- Federico Izraelevitch. (2016). The Escaramujo Project: instrumentation courses during a road trip across the Americas. Proceeding of the 38th International Conference on High Energy Physics. https://arxiv.org/abs/1611.06205
