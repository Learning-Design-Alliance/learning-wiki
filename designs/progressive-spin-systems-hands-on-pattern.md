---
type: design
id: progressive-spin-systems-hands-on-pattern
title: "Hands-on quantum course pattern: progressive spin systems combining analytical exercises with reproducible simulations"
description: The course is organized as a progression from one spin to two spins (where entanglement is first introduced) to three spins, with each stage pairing analytical calculations and numerical simulations.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: salomo-cedric-karst-and-jürgen-henk-2025
    resource: "https://arxiv.org/abs/2411.05380"
    title: "Salomo Cedric Karst and Jürgen Henk. (2025). Exploring Quantum Entanglement: A Hands-on Course on Spin Dynamics and Entanglement Transfer with Python Modules. https://arxiv.org/abs/2411.05380"
    author: Salomo Cedric Karst and Jürgen Henk
---

# Hands-on quantum course pattern: progressive spin systems combining analytical exercises with reproducible simulations

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 theoretical), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The course is organized as a progression from one spin to two spins (where entanglement is first introduced) to three spins, with each stage pairing analytical calculations and numerical simulations. Through "detailed examples, simulations, and analyses", students explore entanglement fundamentals, and the Python modules "reproduce the presented results and serve as a basis for further projects". Exercises (with solutions in Appendix D) ask students to derive results by hand and then verify or extend them by simulation, with visualization via matplotlib encouraging students to modify the code themselves.

## Design Implications

### Context
#### Requirements
- Students need familiarity with the fundamental postulates of quantum mechanics, state vectors and operators, the Schrödinger equation, and spin-1/2 systems
- Access to a Python environment; the authors use the Thonny IDE, which includes numpy and matplotlib
#### Constraints
- Entanglement measures beyond the connected correlation function (e.g. entanglement entropy) are excluded as requiring density matrices, which is beyond the course's scope

### Target Learners
- undergraduate students in their early semesters (physics enthusiasts)

### Learning Goals
- understanding quantum entanglement and its dynamics
- performing analytical and numerical analyses of spin systems

### Claims

- Singlet Connected Correlations Hallmark [+M]
- [The article reports that a spin-first, discrete-variable approach gives students more opportunities to understand quantum concepts independently of heavy mathematics](../claims/spin-first-approach-aids-conceptual-understanding.md) [+W]

## Patterns Used
- [Use-Modify-Create Progression](../patterns/use-modify-create-progression.md): Students first run the provided Python modules to reproduce the presented spin-system results, are encouraged to modify the code themselves (e.g. matplotlib visualizations), and use the modules as a basis for their own further projects

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Spin-system progression** (sequence): [Simple-to-complex sequencing](../elements/simple-to-complex-sequencing.md). Advance from one spin to two spins to three spins, meeting entanglement at the two-spin stage.
2. **Detailed examples study** (model): [Worked Examples](../elements/worked-examples.md). Explore entanglement fundamentals through detailed examples, simulations, and analyses.
3. **Hand derivation exercises** (practice): [Practice](../elements/practice.md). Derive results by hand in exercises with solutions available in Appendix D.
4. **Simulation verification** (verify): [Simulation](../elements/simulation.md). Verify or extend the hand-derived results with numerical simulations.
5. **Code modification and projects** (extend): [Scaffolded Inquiry](../elements/scaffolded-inquiry.md). Move from reproducing presented results to modifying the matplotlib code themselves and building further projects.

## Related Designs

- Spin Dynamics Python Modules
- [Five-chapter progression from programming-language basics to complex numerical simulations of quantum circuits and interacting particles with spin](five-chapter-language-to-simulation-progression.md)
- [Begin introductory quantum mechanics with two-level systems to immerse students in inherently quantum phenomena and reduce mathematical demands](two-level-systems-first-quantum-curriculum.md)
- [Progressive rope-skipping sequencing: one new exercise per session with review-and-connect phases](progressive-rope-skipping-sequencing-pattern.md)

## Examples
-

## Key Sources
- Salomo Cedric Karst and Jürgen Henk. (2025). Exploring Quantum Entanglement: A Hands-on Course on Spin Dynamics and Entanglement Transfer with Python Modules. https://arxiv.org/abs/2411.05380
