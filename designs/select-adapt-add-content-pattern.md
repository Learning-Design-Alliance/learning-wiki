---
type: design
id: select-adapt-add-content-pattern
title: "Scenario-based design pattern: select a scenario, adapt it to context, then add domain content"
description: The SCY design pattern treats instructional design as selecting a reusable pedagogical scenario blueprint, adapting it, and adding domain content.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-29
sources:
  - id: ton-de-jong-2012
    resource: "https://doi.org/10.1007/s11423-012-9258-1"
    title: "Ton de Jong, Armin Weinberger, Isabelle Girault, Anders Kluge, Ard W. Lazonder, Margus Pedaste, Sten Ludvigsen, Muriel Ney, Barbara Wasson, Astrid Wichmann, Caspar Geraedts, Adam Giemza, Tasos Hovardas, Rachel Julien, Wouter R. van Joolingen, Anne Lejeune, Constantinos C. Manoli, Yuri Matteman, Tago Sarapuu, Alex Verkade, Vibeke Vold, Zacharias C. Zacharia. (2012). Using scenarios to design complex technology-enhanced learning environments. Education Tech Research Dev, 60, 883–901. https://doi.org/10.1007/s11423-012-9258-1"
    author: Ton de Jong, Armin Weinberger, Isabelle Girault, Anders Kluge, Ard W. Lazonder, Margus Pedaste, Sten Ludvigsen, Muriel Ney, Barbara Wasson, Astrid Wichmann, Caspar Geraedts, Adam Giemza, Tasos Hovardas, Rachel Julien, Wouter R. van Joolingen, Anne Lejeune, Constantinos C. Manoli, Yuri Matteman, Tago Sarapuu, Alex Verkade, Vibeke Vold, Zacharias C. Zacharia
---

# Scenario-based design pattern: select a scenario, adapt it to context, then add domain content

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The SCY design pattern treats instructional design as selecting a reusable pedagogical scenario blueprint, adapting it, and adding domain content. The original two-step process (select scenario, instantiate with content) was extended in practice with an intermediate adaptation stage: "the initial two-step design process (select scenario, instantiate with content) was extended with an intermediate stage in which designers adapted a scenario by leaving out LASs" or specific ELOs that did not fit their context. Designers first decide target group and learning goals, select one of the 12 scenarios, then specify assignments, resources, and ELO-specific information. The scenario functions as an overall framework from which elements can be omitted while its character and structure are preserved.

## Design Implications

### Context
#### Requirements
- A fixed collection of pedagogical scenarios available in the technical infrastructure
- Domain content in the form of assignment texts, resources, and ELO-specific information
#### Constraints
- Designers did not follow a scenario unthinkingly; LASs were left out, combined, or repeated, and larger missions were divided into content-related parts each following the scenario individually

### Target Learners
- Instructional designers of technology-enhanced learning environments

### Learning Goals
- Consistent pedagogy across missions
- Reduced mission development time

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Define goals** (frame): no wiki element named. Decide the target group and learning goals before choosing a scenario.
2. **Select scenario** (select): [Scenario-Based Learning](../elements/scenario-based-learning.md). Choose one of the 12 reusable pedagogical scenario blueprints.
3. **Adapt scenario** (adapt): [Scenario-Based Learning](../elements/scenario-based-learning.md). Tailor the scenario to context by leaving out LASs or ELOs that do not fit.
4. **Instantiate with content** (instantiate): no wiki element named. Specify assignments, resources, and ELO-specific information within the scenario framework.

## Related Designs
- 

## Examples
-

## Key Sources
- Ton de Jong, Armin Weinberger, Isabelle Girault, Anders Kluge, Ard W. Lazonder, Margus Pedaste, Sten Ludvigsen, Muriel Ney, Barbara Wasson, Astrid Wichmann, Caspar Geraedts, Adam Giemza, Tasos Hovardas, Rachel Julien, Wouter R. van Joolingen, Anne Lejeune, Constantinos C. Manoli, Yuri Matteman, Tago Sarapuu, Alex Verkade, Vibeke Vold, Zacharias C. Zacharia. (2012). Using scenarios to design complex technology-enhanced learning environments. Education Tech Research Dev, 60, 883–901. https://doi.org/10.1007/s11423-012-9258-1
