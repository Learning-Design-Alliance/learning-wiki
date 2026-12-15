---
type: design
id: avatar-entrustment-simulation-paradigm
title: Avatar-based ad hoc entrustment simulation with 36 clinical scenarios and FACSGen-animated expressions
description: "A cost-effective online simulation paradigm for studying entrustment decisions: participants read 36 narrative clinical entrustment scenarios in randomized order and viewed two 5-second avatar videos per scenario, dec..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: bauermann-moritz-2026
    resource: "https://journals.publisso.de/en/journals/jme/volume43/zma001810"
    title: "Bauermann Moritz, Schindler Ann-Kathrin, Kuchenbaur Marco, Rühl Jasmin, Reinert Patrick, Kunz Miriam, Friedrich-Welz Sarah, André Elisabeth, Rotthoff Thomas. (2026). Smiling and first impressions in ad hoc entrustment decisions: An avatar-based simulation study. GMS Journal for Medical Education 43(2): Doc16. https://journals.publisso.de/en/journals/jme/volume43/zma001810"
    author: Bauermann Moritz, Schindler Ann-Kathrin, Kuchenbaur Marco, Rühl Jasmin, Reinert Patrick, Kunz Miriam, Friedrich-Welz Sarah, André Elisabeth, Rotthoff Thomas
---

# Avatar-based ad hoc entrustment simulation with 36 clinical scenarios and FACSGen-animated expressions

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (2 for, 2 against) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
A cost-effective online simulation paradigm for studying entrustment decisions: participants read 36 narrative clinical entrustment scenarios in randomized order and viewed two 5-second avatar videos per scenario, deciding dichotomously whether to entrust the task and rating trustworthiness on a 4-point Likert scale (0 to 3). "The trustees were represented by avatars. After each scenario, the participants viewed two 5-second videos of these avatars." Facial expressions (Duchenne smile, neutral) were standardized using FACSGen action units; 18 female and 18 male avatars were each shown once per expression.

## Design Implications

### Context
#### Requirements
- Standardized facial expressions animated via Facial Action Coding System action units for clarity and reproducibility.
#### Constraints
- The authors note avatar realism was limited by FACS compatibility restrictions, which limited reproducibility and standardization of expressions; only avatars' heads were designed to focus on facial expressions.

### Target Learners
- medical students (second and fourth semester)

### Learning Goals
- ad hoc entrustment decision-making within the entrustable professional activities framework

### Claims

- [Trustworthiness Positively Correlated Ad Hoc Entrustment](../claims/trustworthiness-positively-correlated-ad-hoc-entrustment.md) [+M]
- [A Duchenne smile versus a neutral expression does not increase the likelihood of positive ad hoc entrustment decisions by medical students](../claims/duchenne-smile-no-entrustment-effect.md) [-W]
- [Medical students vary randomly in entrustment behavior and trustworthiness assessments, while avatar trustees produced no random effects](../claims/participant-variability-avatar-null-random-effects.md) [+W]
- [A Duchenne smile versus a neutral expression does not increase medical students' trustworthiness ratings of avatar trustees](../claims/duchenne-smile-no-trustworthiness-effect.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Read entrustment scenario** (situate): [Problem Scenario](../elements/problem-scenario.md). Reads each of 36 narrative clinical entrustment scenarios, presented in randomized order.
2. **View avatar videos** (observe): [Simulation](../elements/simulation.md). Watches two 5-second videos of avatar trustees displaying standardized facial expressions.
3. **Entrustment decision** (decide): [Decision-Making](../elements/decision-making.md). Decides dichotomously whether to entrust the clinical task to the trustee.
4. **Trustworthiness rating** (rate): no wiki element named. Rates the trustee's trustworthiness on a 4-point Likert scale from 0 to 3.

## Principles Applied
- [Simulations & Immersive Virtual Environments](../principles/simulations-immersive-virtual-environments.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Bauermann Moritz, Schindler Ann-Kathrin, Kuchenbaur Marco, Rühl Jasmin, Reinert Patrick, Kunz Miriam, Friedrich-Welz Sarah, André Elisabeth, Rotthoff Thomas. (2026). Smiling and first impressions in ad hoc entrustment decisions: An avatar-based simulation study. GMS Journal for Medical Education 43(2): Doc16. https://journals.publisso.de/en/journals/jme/volume43/zma001810
