---
type: design
id: forensic-molecular-biology-vr-prototype
title: "Forensic molecular biology VR prototype: virtual crime scene and three-room DNA lab in a 3DVLE"
description: "A 3D virtual learning environment built in the TESLA project consisting of two areas: a crime scene with a dead body, police officer and witness NPCs, and biological evidence such as bloodstains, cigarette butts, hair..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: ewais-2024
    resource: "https://doi.org/10.3390/app14177513"
    title: "Ewais, A.; Mystakidis, S.; Khalilia, W.; Diab, S.; Christopoulos, A.; Khasib, S.; Yahya, B.; Hatzilygeroudis, I. (2024). Virtual Reality Immersive Simulations for a Forensic Molecular Biology Course—A Quantitative Comparative Study. Appl. Sci. 14(17), 7513. https://doi.org/10.3390/app14177513"
    author: Ewais, A.; Mystakidis, S.; Khalilia, W.; Diab, S.; Christopoulos, A.; Khasib, S.; Yahya, B.; Hatzilygeroudis, I
---

# Forensic molecular biology VR prototype: virtual crime scene and three-room DNA lab in a 3DVLE

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
A 3D virtual learning environment built in the TESLA project consisting of two areas: a crime scene with a dead body, police officer and witness NPCs, and biological evidence such as bloodstains, cigarette butts, hair and a bloody knife; and a molecular biology lab with three rooms for DNA preparation/extraction, amplification, and data analysis/interpretation. Students role-play as detectives, collect evidence, run DNA profiling, and answer quiz questions, with multimedia materials and individual progress reports generated per login session. The article states the scenario "enabled students to explore virtual crime scenes, examine them professionally and collect biological forensic evidence".

## Design Implications

### Context
#### Requirements
- Computers with internet connection in university labs; 3D application, web and database servers; C# scripting in OpenSim with a MySQL database; predefined activities and assessment quizzes integrated in the virtual world
#### Constraints
- Developed for a forensic molecular biology course in two Palestinian universities within the TESLA Erasmus+ project

### Target Learners
- Undergraduate forensic molecular biology students in higher education

### Learning Goals
- Identify and collect forensic evidence
- Handle genomic DNA and perform DNA profiling tests
- Interpret DNA analysis results
- Develop problem-solving, communication and cooperation skills

### Claims

- [Vr Modality No Difference Most Perceptions](../claims/vr-modality-no-difference-most-perceptions.md) [+M]
- [Content relevance, visual quality, animation realism, learning-material quality, text clarity and transversal-skill development correlate with learners' intention to adopt VR training](../claims/correlates-of-vr-adoption-intention.md) [+W]
- [Face-to-face students rated content relevance and overall impression of learning in the 3D environment significantly more positively than online students](../claims/facetoface-higher-relevance-overall-impression.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Crime scene exploration** (explore): [Problem Scenario](../elements/problem-scenario.md). Students role-play as detectives exploring and examining the virtual crime scene.
2. **Evidence collection** (collect): no wiki element named. Identify and gather biological forensic evidence such as bloodstains, hair and a bloody knife.
3. **DNA lab profiling** (profile): no wiki element named. Run DNA profiling through the lab's three rooms for DNA preparation/extraction, amplification, and data analysis/interpretation.
4. **Assessment quiz** (assess): [Assess performance](../elements/assess-performance.md). Answer the quiz questions integrated in the virtual world.
5. **Progress report** (report): [Provide Feedback](../elements/provide-feedback.md). Receive an individual progress report generated per login session.

## Related Designs

- [TESLA custom instructional design model for deep meaningful learning built on Assure, TPACK and Kirkpatrick](tesla-instructional-design-model-vr.md)
- [Networked 3D insulin-protein CSCL environment with supporting website](3d-insulin-cscl-environment.md)

## Examples
-

## Key Sources
- Ewais, A.; Mystakidis, S.; Khalilia, W.; Diab, S.; Christopoulos, A.; Khasib, S.; Yahya, B.; Hatzilygeroudis, I. (2024). Virtual Reality Immersive Simulations for a Forensic Molecular Biology Course—A Quantitative Comparative Study. Appl. Sci. 14(17), 7513. https://doi.org/10.3390/app14177513
