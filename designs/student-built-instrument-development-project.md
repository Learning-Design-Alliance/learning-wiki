---
type: design
id: student-built-instrument-development-project
title: Student-built instrument development project combining coding, testing, and materials-based construction skills
description: A laboratory instructional pattern in which students themselves build, program, and test a working scientific instrument — here an automatic liposome extruder — from affordable, typically available parts.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-23
sources:
  - id: klisch-2024
    resource: "https://github.com/gschneidergroup/Simplistic-Automatic-Extruder"
    title: "Klisch, S.; Gilbert, D.; Breaux, E.; Dalier, A.; Gupta, S.; Jakobi, B.; Schneider, G. J. (2024). Building a Simplistic Automatic Extruder: Instrument Development Opportunities for the Laboratory. https://github.com/gschneidergroup/Simplistic-Automatic-Extruder"
    author: Klisch, S.; Gilbert, D.; Breaux, E.; Dalier, A.; Gupta, S.; Jakobi, B.; Schneider, G. J
---

# Student-built instrument development project combining coding, testing, and materials-based construction skills

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
A laboratory instructional pattern in which students themselves build, program, and test a working scientific instrument — here an automatic liposome extruder — from affordable, typically available parts. The article states that "Using this approach, students can acquire different skillsets including coding, testing, and advanced use of building materials based on their properties." The project is designed to fit the limited hours of a typical student researcher, can be expanded once completed, and can be adapted to student background in mechanical engineering, software engineering, chemistry, or other fields, enabling interdisciplinary cooperation.

## Design Implications

### Context
#### Requirements
- Two syringe pumps and a computer, plus an Avanti Mini-Extruder, gastight syringes, membranes, and filter supports
- Basic knowledge of LabVIEW, which the article notes is provided in entry level textbooks
#### Constraints
- The flow rate-based extrusion system cannot be adjusted to mimic manual extrusion by adjusting the flow rate throughout the process

### Target Learners
- undergraduate to graduate students in STEM laboratory courses and research laboratories

### Learning Goals
- instrument development and construction
- coding and software development
- scientific testing and problem solving
- self-assembly and fluid dynamics concepts

### Claims
- Automatic Extruder Better Reproducibility Larger Diameter [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Build the instrument** (construct): [Solution Development](../elements/solution-development.md). Students themselves build a working scientific instrument from affordable, typically available parts.
2. **Program it** (code): no wiki element named. Students write the software (LabVIEW) that automates the flow rate-based extrusion system.
3. **Test and troubleshoot** (verify): [Experimentation](../elements/experimentation.md). Students test the instrument and solve problems, e.g. the constraint that flow rate cannot mimic manual extrusion.
4. **Expand and adapt** (extend): no wiki element named. Once completed, the project can be expanded and adapted to student background, enabling interdisciplinary cooperation.

## Related Designs
- 

## Examples
-

## Key Sources
- Klisch, S.; Gilbert, D.; Breaux, E.; Dalier, A.; Gupta, S.; Jakobi, B.; Schneider, G. J. (2024). Building a Simplistic Automatic Extruder: Instrument Development Opportunities for the Laboratory. https://github.com/gschneidergroup/Simplistic-Automatic-Extruder
