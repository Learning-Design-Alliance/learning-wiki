---
type: design
id: gw-explorer-scaffolded-notebook-progression
title: Scaffolded progressive notebook sequence moving from foundational physics to authentic data-analysis workflows
description: "The curriculum is \"built as a progressive sequence of computational Jupyter notebooks that guide students from foundational GW physics to simplified yet authentic data analysis workflows\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: rachel-langgin-2026
    resource: "https://github.com/rlanggin/GW_Explorer_A_Beginners_Guide"
    title: "Rachel Langgin, Bradlee Tejeda and Carl-Johan Haster. (2026). GW Explorer: A Beginner's Guide –– Developing a Computational Gravitational-Wave Outreach Curriculum for High School Students. https://github.com/rlanggin/GW_Explorer_A_Beginners_Guide"
    author: Rachel Langgin, Bradlee Tejeda and Carl-Johan Haster
---

# Scaffolded progressive notebook sequence moving from foundational physics to authentic data-analysis workflows

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The curriculum is "built as a progressive sequence of computational Jupyter notebooks that guide students from foundational GW physics to simplified yet authentic data analysis workflows". Each notebook combines narrative, executable code, guided exercises, and interactive plotting. "The scaffolded structure is intentional as students build enough conceptual and computational footing in early notebooks to engage meaningfully with GW data by the end of the sequence."

## Design Implications

### Context
#### Requirements
- Each notebook must weave narrative explanations, executable Python code, guided exercises, and interactive plotting in a unified environment.
#### Constraints
- 

### Target Learners
- high school students
- early undergraduate students

### Learning Goals
- gravitational-wave physics
- waveform simulation and matched-filter concepts
- Bayesian parameter estimation

### Claims

- [High school participants' coding confidence rose with the curriculum, with 67% reporting intermediate-level confidence after Notebooks 2 and 3 versus 33% beginner-level confidence after Notebook 1](../claims/gw-explorer-coding-confidence-gains-high-school.md) [+W]

## Patterns Used
- [Simulate-Then-Authenticate](../patterns/simulate-then-authenticate.md): Sequencing the notebook series so students first build conceptual footing in gravitational-wave physics, then practice analysis in simplified simulated workflows, and finally run authentic GW data-analysis workflows by the end of the sequence

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Foundational GW physics** (build footing): [Guided Practice](../elements/guided-practice.md). Guides students through early notebooks that weave narrative, executable code, and guided exercises to build conceptual and computational footing.
2. **Simulated analysis practice** (practice): [Simulation](../elements/simulation.md). Has students practice analysis skills in simplified simulated GW workflows.
3. **Authentic data analysis** (authenticate): [Data Analysis](../elements/data-analysis.md). Has students run authentic GW data-analysis workflows by the end of the sequence.

## Related Designs

- [Gradual-difficulty Jupyter Notebook curriculum combining in-person introductory sessions with asynchronous application notebooks](gradual-difficulty-jn-lab-curriculum.md)
- [Scaffolded lab curriculum that staggers learning outcomes and gradually reduces instructional guidance](scaffolded-lab-curriculum-staggered-outcomes.md)

## Examples
-

## Key Sources
- Rachel Langgin, Bradlee Tejeda and Carl-Johan Haster. (2026). GW Explorer: A Beginner's Guide –– Developing a Computational Gravitational-Wave Outreach Curriculum for High School Students. https://github.com/rlanggin/GW_Explorer_A_Beginners_Guide
