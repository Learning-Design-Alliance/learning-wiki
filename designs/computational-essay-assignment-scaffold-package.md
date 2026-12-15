---
type: design
id: computational-essay-assignment-scaffold-package
title: Computational essay assignment with scaffold package (seed simulations, example essays, rubric, help sessions, presentations)
description: "A computational essay is \"a genre of scientific writing that combines live code, written prose, mathematics, and pictures or diagrams in order to make an argument, explain an idea, or tell a story\", written in computa..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: tor-ole-odden-and-anders-malthe-sørenssen-2019
    resource: "https://arxiv.org/abs/2004.11074"
    title: "Tor Ole Odden and Anders Malthe-Sørenssen. (2019). Using Computational Essays to Scaffold Professional Physics Practice. https://arxiv.org/abs/2004.11074"
    author: Tor Ole Odden and Anders Malthe-Sørenssen
---

# Computational essay assignment with scaffold package (seed simulations, example essays, rubric, help sessions, presentations)

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A computational essay is "a genre of scientific writing that combines live code, written prose, mathematics, and pictures or diagrams in order to make an argument, explain an idea, or tell a story", written in computational notebooks such as Jupyter. The UiO design pairs the assignment with scaffolds: a written project description, a 5-category 0-4 rubric with a 14/20 pass threshold, stripped-down seed simulations (storm cloud, lightning, cyclotron, railgun, magnetic bottle, and later neuron, polar molecules, dipole antenna), example essays in an online showroom, weekly drop-in help sessions, and mock research-group presentations of 8 or 13 minutes plus two minutes of questions.

## Design Implications

### Context
#### Requirements
- Students need baseline programming and numerical-methods preparation; the design presupposes a level of computational literacy, and scaffolds (examples, prompts, help sessions) must be provided.
- A pass threshold of at least 70% (14/20) on the rubric was specified.
#### Constraints
- The authors note universities without computation integrated into physics courses may struggle to replicate the intervention, though scaffolds can be tuned by adding guidelines or adjusting seed complexity.

### Target Learners
- 3rd-semester undergraduate physics students

### Learning Goals
- defining and answering a self-chosen research question via simulation
- identifying and addressing model assumptions
- scientific communication of methods and results

### Claims
- [Essay Corpus Coding And Narrative Features](../claims/essay-corpus-coding-and-narrative-features.md) [+M]
- [Self Reported Conceptual Gains From Essays](../claims/self-reported-conceptual-gains-from-essays.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Framed assignment** (orient): [Provide guidance](../elements/provide-guidance.md). A written project description and rubric scaffold set the essay task before work begins.
2. **Pose a question** (frame): [Question Formulation](../elements/question-formulation.md). Each student defines a self-chosen research question to pursue through simulation.
3. **Start from a seed** (build): [Simulation](../elements/simulation.md). Learners extend a stripped-down seed simulation of their chosen physical system.
4. **Study exemplars** (model): [Worked Examples](../elements/worked-examples.md). Learners examine complete example essays in an online showroom before writing their own.
5. **Draft with support** (develop): [Provide guidance](../elements/provide-guidance.md). Students build the essay while attending weekly drop-in help sessions.
6. **Present to a mock group** (communicate): [Performance-Based Assessment](../elements/performance-based-assessment.md). Students present their work as in a research group and field questions.
7. **Rubric-scored essay** (judge): [Summative Assessment](../elements/summative-assessment.md). The finished essay is scored against the rubric and must clear the pass threshold.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)

## Related Designs

- [Computational Letter writing assignment in a Jupyter notebook addressed to an external reader](computational-letter-jupyter-assignment.md)

## Examples
-

## Key Sources
- Tor Ole Odden and Anders Malthe-Sørenssen. (2019). Using Computational Essays to Scaffold Professional Physics Practice. https://arxiv.org/abs/2004.11074
