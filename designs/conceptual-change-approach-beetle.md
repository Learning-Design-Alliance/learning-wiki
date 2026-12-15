---
type: design
id: conceptual-change-approach-beetle
title: Conceptual change instructional approach for countering naïve science conceptions
description: The conceptual change method is a science-instruction framework the article adopts as the organizing approach for its electricity curriculum.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-27
sources:
  - id: dzikovska-2014
    resource: "https://doi.org/10.1007/s40593-014-0017-9"
    title: "Dzikovska, M., Steinhauser, N., Farrow, E., Moore, J., & Campbell, G. (2014). BEETLE II: Deep Natural Language Understanding and Automatic Feedback Generation for Intelligent Tutoring in Basic Electricity and Electronics. International Journal of Artificial Intelligence in Education, 24, 284–332. https://doi.org/10.1007/s40593-014-0017-9"
    author: "Dzikovska, M., Steinhauser, N., Farrow, E., Moore, J., & Campbell, G"
---

# Conceptual change instructional approach for countering naïve science conceptions

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The conceptual change method is a science-instruction framework the article adopts as the organizing approach for its electricity curriculum. It has two key processes: students are "presented with unavoidable and incontrovertible evidence that explicitly contradicts their existing na¨ıve conception(s)" and are then "guided just enough to allow them to generate an accurate conceptualization" of the domain. BEETLE II implements it with simulation exercises that contradict misconceptions followed by reflective dialogue, leveraging Socratic tutoring and self-explanation research.

## Design Implications

### Context
#### Requirements
- Instruction must present evidence that directly contradicts students' existing naïve conceptions
- A guided reflection stage must help students generate accurate new conceptualizations
#### Constraints
- The article applies it to the sub-topic of electricity and electric circuits

### Target Learners
- students with no prior knowledge of electronics and electricity

### Learning Goals
- conceptual understanding of basic electricity and electric circuits
- overcoming common physics misconceptions

### Claims
- [Beetle Ii Large Learning Gains Vs Control](../claims/beetle-ii-large-learning-gains-vs-control.md) [+M]

## Patterns Used
- [Socratic Tutoring Dialogue](../patterns/socratic-tutoring-dialogue.md): the guided-reflection stage, where after simulation evidence contradicts their naïve conceptions, students are led through reflective dialogue that probes their errors with questions and counterexamples and fades support 'just enough' until they generate the accurate conception themselves

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Confront misconceptions** (provoke conflict): [Simulation](../elements/simulation.md). Present simulation exercises whose unavoidable evidence explicitly contradicts students' existing naïve conceptions.
2. **Guided reflective dialogue** (guide reflection): [Structured Questioning](../elements/structured-questioning.md). Lead students through Socratic dialogue that probes their errors with questions and counterexamples.
3. **Generate accurate conception** (rebuild understanding): no wiki element named. With support faded 'just enough', students generate an accurate new conceptualization of electricity themselves.

## Related Designs
- 

## Examples
-

## Key Sources
- Dzikovska, M., Steinhauser, N., Farrow, E., Moore, J., & Campbell, G. (2014). BEETLE II: Deep Natural Language Understanding and Automatic Feedback Generation for Intelligent Tutoring in Basic Electricity and Electronics. International Journal of Artificial Intelligence in Education, 24, 284–332. https://doi.org/10.1007/s40593-014-0017-9
