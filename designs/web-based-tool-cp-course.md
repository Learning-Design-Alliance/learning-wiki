---
type: design
id: web-based-tool-cp-course
title: Customized web-based tool supporting PS and traditional course groups
description: "A customized web-based tool offered two student interfaces, one per instructional group, with different menu functions but the same interface design principles: limited text per page, scrolling avoided, and multimedia..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-01
sources:
  - id: uysal-2014
    resource: "https://doi.org/10.30935/cedtech/6125"
    title: "Uysal, M. P. (2014). Improving First Computer Programming Experiences: The Case of Adapting a Web-Supported and Well-Structured Problem-Solving Method to a Traditional Course. Contemporary Educational Technology, 5(3), 198-217. https://doi.org/10.30935/cedtech/6125"
    author: "Uysal, M. P."
---

# Customized web-based tool supporting PS and traditional course groups

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A customized web-based tool offered two student interfaces, one per instructional group, with different menu functions but the same interface design principles: limited text per page, scrolling avoided, and multimedia learning principles applied, including "spatial contiguity", so that flowcharts and pseudo codes supported integrated display of text and images. For the PS group it guided and supported PS activities and presented course materials, conceptual models, practice problems and worked examples; for the control group it only posted course materials.

## Design Implications

### Context
#### Requirements
- Application of multimedia learning principles ([Mayer, 2009](https://doi.org/10.1017/cbo9780511811678)) in page design
- Instructor guidance, since hypermedia enhanced understanding only "if it is guided by an instructor and supported by a PS context"
#### Constraints
- The tool served as an instructional guide only for the PS group's instructors; the control group's tool function was posting materials only

### Target Learners
- first-year undergraduate novice programmers

### Learning Goals
- C programming achievement
- problem-solving perceptions

### Claims
- [Ps Instruction Higher Cp Achievement](../claims/ps-instruction-higher-cp-achievement.md) [+M]

## Patterns Used
- [Multimedia Learning](../patterns/multimedia-learning.md): applying Mayer's multimedia principles in the tool's page design for novice C programmers—integrating text with flowcharts and pseudocode under spatial contiguity, limiting text per page, and avoiding scrolling—when presenting course materials, conceptual models, worked examples and practice problems

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Course materials** (present content): no wiki element named. The tool presents course materials and conceptual models with text and images integrated under spatial contiguity.
2. **Worked examples** (model solutions): [Worked Examples](../elements/worked-examples.md). Learners study worked examples presented by the tool.
3. **Practice problems** (apply skills): [Practice](../elements/practice.md). Learners work through the practice problems presented by the tool.
4. **PS activities** (guided application): [Provide guidance](../elements/provide-guidance.md). The tool guides and supports learners' problem-solving activities under instructor guidance.

## Principles Applied
- [Multimedia Learning](../principles/multimedia-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Uysal, M. P. (2014). Improving First Computer Programming Experiences: The Case of Adapting a Web-Supported and Well-Structured Problem-Solving Method to a Traditional Course. Contemporary Educational Technology, 5(3), 198-217. https://doi.org/10.30935/cedtech/6125
