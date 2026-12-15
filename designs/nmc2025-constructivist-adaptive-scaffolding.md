---
type: design
id: nmc2025-constructivist-adaptive-scaffolding
title: Adaptive AI scaffolding within a constructivist, inquiry-based learning design
description: The article grounds NMC2025 in constructivist and inquiry-based learning models, positioning the learner as an active participant while AI and automation provide scaffolding that minimizes cognitive load.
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

# Adaptive AI scaffolding within a constructivist, inquiry-based learning design

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article grounds NMC2025 in constructivist and inquiry-based learning models, positioning the learner as an active participant while AI and automation provide scaffolding that minimizes cognitive load. The authors write that "NMC2025 provides scaffolding in multiple adaptive layers" and that the AI assistant "modulates the difficulty by tailoring its feedback to the student's inputs", diagnosing knowledge gaps (e.g., a too-low cutoff energy) or offering subtler optimization tips for stronger inputs. Inquiry cycles run from broad question through hypothesis generation, experiment design, observation, and reflection, with the AI accommodating student-initiated deviations.

## Design Implications

### Context
#### Requirements
- Learners must actively input, justify, and revise simulation parameters; the AI asks the student to make choices rather than proceeding autonomously.
#### Constraints
- The system does not explicitly maintain a long-term user model: it "does not store past student performance or misconceptions yet", performing only implicit step-wise student modeling.

### Target Learners
- advanced STEM learners, including graduate students

### Learning Goals
- scientific decision-making
- inquiry skills
- self-directed learning and verification of AI information

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pose the broad question** (frame): [Question Formulation](../elements/question-formulation.md). Open each inquiry cycle from a broad question.
2. **Hypothesize and design the experiment** (plan): [Experimentation](../elements/experimentation.md). Generate hypotheses and design experiments to test them.
3. **Set simulation parameters** (decide): [Decision-Making](../elements/decision-making.md). Actively input, justify, and revise simulation parameters as choices the AI requests rather than proceeding autonomously.
4. **Receive adaptive AI feedback** (scaffold): [Adaptive Learning](../elements/adaptive-learning.md). Get feedback tailored to their inputs, with knowledge gaps diagnosed or subtler optimization tips offered for stronger inputs.
5. **Observe outcomes** (investigate): [Simulation](../elements/simulation.md). Run the simulation, observe consequences, and iterate, with the AI accommodating student-initiated deviations.
6. **Reflect and revise** (consolidate): no wiki element named. Reflect on observations and revise parameters and understanding based on evidence and feedback.

## Principles Applied
- [Inquiry-based Learning](../principles/inquiry-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Barrionuevo, S. D., & Aguirre, M. H. (2025). AI-Guided Quantum Material Simulator for Education. Case Example: The Neuromorphic Materials Calculator 2025. https://unizar.es. [doi:10.48550/arxiv.2509.20372](https://doi.org/10.48550/arxiv.2509.20372)
