---
type: design
id: dbss-teaching-method-framework
title: "Defect-Based Scenario Simulation: error-embedded high-fidelity simulation for specialized skills training"
description: DBSS is an instructional method that uses simulation technology to create highly realistic, immersive clinical environments in which procedural flaws or latent risks are deliberately embedded.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: ma-yanli-2026
    resource: "https://doi.org/10.1186/s12909-026-09098-7"
    title: "Ma Yanli, Li Han, Zhang Huan, Gao Fengli, Ma Xiaobei. (2026). Defect-based scenario simulation teaching in the specialized skills training of nurse anesthetists: a before–after within-subject design. BMC Medical Education. https://doi.org/10.1186/s12909-026-09098-7"
    author: Ma Yanli, Li Han, Zhang Huan, Gao Fengli, Ma Xiaobei
---

# Defect-Based Scenario Simulation: error-embedded high-fidelity simulation for specialized skills training

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q1` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
DBSS is an instructional method that uses simulation technology to create highly realistic, immersive clinical environments in which procedural flaws or latent risks are deliberately embedded. The article defines it as one where "the deliberate embedding of procedural flaws or latent risks within high-fidelity clinical simulations" compels learners to identify, analyze, and resolve problems. It aligns with Kolb's experience–reflection–conceptualization–application cycle and reflective learning theory, moving trainees from passive execution to active thinking. The article notes DBSS currently lacks an independent theoretical framework.

## Design Implications

### Context
#### Requirements
- A scenario development team to design defect-based scripts grounded in standard operating procedures, real clinical cases and teaching goals
#### Constraints
- DBSS currently lacks an independent theoretical framework, per the article

### Target Learners
- practicing nurse anesthetists with at least one year of anesthesia nursing experience

### Learning Goals
- specialized anesthesia nursing skills
- clinical judgment and risk prevention awareness
- critical thinking disposition

### Claims
- [Dbss Improves Na Core Skill Scores](../claims/dbss-improves-na-core-skill-scores.md) [+W]
- [Dbss Reduces Clinical Practice Error Rates](../claims/dbss-reduces-clinical-practice-error-rates.md) [+W]

## Patterns Used
- [Error-Embedded Simulation (Room of Horrors)](../patterns/error-embedded-simulation.md): Runs its core sequence as a realistic high-fidelity clinical scenario with deliberately embedded procedural flaws or latent risks that nurse anesthetists must detect, analyze, and resolve, then consolidate through reflection, adapted to specialized anesthesia nursing training

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Immersive scenario** (immerse): [Simulation](../elements/simulation.md). Enters a highly realistic, immersive clinical environment run as a high-fidelity scenario.
2. **Embedded flaws** (challenge): no wiki element named. Confronts deliberately embedded procedural flaws and latent risks that disrupt routine execution.
3. **Detect and resolve** (problem-solve): [Problem Scenario](../elements/problem-scenario.md). Identifies, analyzes, and resolves the embedded problems within the running scenario.
4. **Reflective consolidation** (consolidate): [Debrief](../elements/debrief.md). Consolidates the experience through reflection after the scenario.

## Principles Applied
- [Experiential Learning](../principles/experiential-learning.md)
- [Reflection](../principles/reflection.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Ma Yanli, Li Han, Zhang Huan, Gao Fengli, Ma Xiaobei. (2026). Defect-based scenario simulation teaching in the specialized skills training of nurse anesthetists: a before–after within-subject design. BMC Medical Education. https://doi.org/10.1186/s12909-026-09098-7
