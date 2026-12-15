---
type: design
id: ciclo-dialectico-adaptativo-odychess
title: "Ciclo Dial´ectico-Adaptativo: a five-phase iterative teaching-learning cycle (thesis, antithesis, synthesis, reflection, adaptation)"
description: "The article's core process model: learning proceeds through an iterative \"Ciclo Dial´ectico-Adaptativo\" in which a problem scenario is posed (thesis), the facilitator confronts the learner's ideas with questions and c..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: ernesto-giralt-hernandez-2025
    resource: "https://arxiv.org/abs/2505.06652"
    title: "Ernesto Giralt Hernandez, Lazaro Antonio Bueno Perez. (2025). Enfoque Odychess: Un m´etodo dial´ectico, constructivista y adaptativo para la ense˜nanza del ajedrez con inteligencias artificiales generativas. https://arxiv.org/abs/2505.06652"
    author: Ernesto Giralt Hernandez, Lazaro Antonio Bueno Perez
---

# Ciclo Dial´ectico-Adaptativo: a five-phase iterative teaching-learning cycle (thesis, antithesis, synthesis, reflection, adaptation)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The article's core process model: learning proceeds through an iterative "Ciclo Dial´ectico-Adaptativo" in which a problem scenario is posed (thesis), the facilitator confronts the learner's ideas with questions and counterexamples generating cognitive conflict (antithesis), the learner builds a solution integrating what was learned (synthesis), reflects and abstracts a transferable principle, and instruction is adapted before the next challenge. The article states it "asegura tanto la construcci´on dial´ogica del conocimiento como la adaptaci´on continua al nivel del aprendiz" and that it operates "desde la micro-interacci´on en un solo problema hasta la planificaci´on a lo largo de m´ultiples sesiones". It combines dialectics, constructivism, scaffolding, problem-based learning and adaptability, and can be orchestrated by a teacher with a group or by a student one-to-one with the IA tutor.

## Design Implications

### Context
#### Requirements
- A facilitator (human or IA) able to pose problem scenarios, confront learner ideas with questions and counterexamples, and adjust the difficulty of the next challenge according to observed performance
#### Constraints
- The article presents the cycle as the method's design backbone; its effectiveness is evidenced by the quasi-experimental study rather than by component-level tests of the cycle itself

### Target Learners
- secondary students aged 13-15, beginner-intermediate chess level (ELO estimado < 1200 FIDE)

### Learning Goals
- chess knowledge and strategic understanding
- dialectical and metacognitive reasoning
- problem-solving in novel chess contexts

### Claims
- [Odychess Greater Chess Knowledge Gains Than Traditional](../claims/odychess-greater-chess-knowledge-gains-than-traditional.md) [+M]
- [Odychess Greater Metacognitive Skills Gains](../claims/odychess-greater-metacognitive-skills-gains.md) [+M]

## Patterns Used
- [Socratic Tutoring Dialogue](../patterns/socratic-tutoring-dialogue.md): its thesis–antithesis–synthesis sequence runs the pattern's phases in its chess setting: the facilitator (teacher or IA tutor) poses a problem scenario withholding the solution, elicits and probes the learner's ideas with questions and counterexamples rather than corrections to generate cognitive conflict, has the learner build and justify the solution, and adapts/fades support by adjusting the next challenge's difficulty

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Thesis** (pose problem): [Problem Scenario](../elements/problem-scenario.md). The facilitator poses a problem scenario for the learner to engage with.
2. **Antithesis** (provoke conflict): [Cognitive Conflict](../elements/cognitive-conflict.md). The facilitator confronts the learner's ideas with questions and counterexamples to generate cognitive conflict.
3. **Synthesis** (build solution): [Guided Inquiry](../elements/guided-inquiry.md). The learner builds a solution integrating what was learned, with facilitator probing rather than corrections.
4. **Reflection** (abstract principle): [Enhance retention and transfer](../elements/enhance-retention-and-transfer.md). The learner reflects and abstracts a transferable principle from the problem experience.
5. **Adaptation** (adjust challenge): no wiki element named. Instruction is adapted by adjusting the difficulty of the next challenge based on observed performance.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)
- [Adaptive Learning](../principles/adaptive-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Ernesto Giralt Hernandez, Lazaro Antonio Bueno Perez. (2025). Enfoque Odychess: Un m´etodo dial´ectico, constructivista y adaptativo para la ense˜nanza del ajedrez con inteligencias artificiales generativas. https://arxiv.org/abs/2505.06652
