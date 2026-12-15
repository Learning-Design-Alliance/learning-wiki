---
type: design
id: nmc2025-three-mode-workflow
title: "Three-mode graduated workflow: known-material simulation, AI-guided discovery, and frontier material setup"
description: NMC2025 organizes the learning journey into three operational modes of increasing learner autonomy.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: barrionuevo-2025
    resource: "https://unizar.es"
    title: "Barrionuevo, S. D., & Aguirre, M. H. (2025). AI-Guided Quantum Material Simulator for Education. Case Example: The Neuromorphic Materials Calculator 2025. https://unizar.es"
    author: "Barrionuevo, S. D., & Aguirre, M. H"
---

# Three-mode graduated workflow: known-material simulation, AI-guided discovery, and frontier material setup

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
NMC2025 organizes the learning journey into three operational modes of increasing learner autonomy. As the results section states, "The system begins with the Welcome module, which orients the student and allows the selection of one of three operational modes": Existing Materials (simulation from a Materials Project ID with AI-justified parameters), Exploring Options (literature-backed AI material discovery cross-validated via MPRester), and Pushing Frontier (guided manual entry of custom, unpublished material systems with iterative AI parameter review). The pattern scales scaffolding from database defaults to expert-level free-form setup.

## Design Implications

### Context
#### Requirements
- Access to the Materials Project database API and an LLM API so that suggestions and parameter critiques include scientific references.
#### Constraints
- The ad hoc input generator currently assumes a basic lattice (ibrav=1, cubic) unless additional symmetry information is given; its literature-evaluation step is a placeholder noted for future enhancement.

### Target Learners
- undergraduate through graduate students, with Pushing Frontier aimed at advanced learners

### Learning Goals
- translating application needs into materials criteria
- DFT parameter selection
- iterative hypothesis refinement

### Claims
- 

## Patterns Used
- [Use-Modify-Create Progression](../patterns/use-modify-create-progression.md): organizing the three operational modes as a graduated autonomy sequence: learners first run simulations on existing Materials Project materials (use), then explore and adapt alternatives with AI-guided discovery (modify), and finally set up their own custom, unpublished material systems (create)

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Welcome & mode selection** (orient & select): [Decision-Making](../elements/decision-making.md). Orients the student and lets them choose one of three operational modes.
2. **Existing Materials** (guided simulation): [Simulation](../elements/simulation.md). Runs a simulation from a Materials Project ID with AI-justified parameters.
3. **Exploring Options** (open discovery): [Inquiry-Based Exploration](../elements/inquiry-based-exploration.md). Carries out literature-backed AI material discovery cross-validated via MPRester.
4. **Pushing Frontier** (supported independence): [Guided Practice](../elements/guided-practice.md). Manually enters custom, unpublished material systems with iterative AI parameter review.

## Related Designs
- 

## Examples
-

## Key Sources
- Barrionuevo, S. D., & Aguirre, M. H. (2025). AI-Guided Quantum Material Simulator for Education. Case Example: The Neuromorphic Materials Calculator 2025. https://unizar.es. [doi:10.48550/arxiv.2509.20372](https://doi.org/10.48550/arxiv.2509.20372)
