---
type: design
id: spot-the-difference-teaching-method-framework
title: "Spot the difference teaching method (SDTM): a game-based observational learning model for clinical skills"
description: "SDTM adapts the childhood \"spot the difference\" game — \"a prototypical change blindness task\" — to clinical skills training."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: yang-liu-2022
    resource: "https://doi.org/10.1186/s12909-022-03612-3"
    title: "Yang Liu, Li Wen, Zou Jian, An Junnan, Zeng Bin, Zheng Yitao, Yang Jiming, Ren Jia. (2022). The application of the spot the difference teaching method in clinical skills training for residents. BMC Medical Education. https://doi.org/10.1186/s12909-022-03612-3"
    author: Yang Liu, Li Wen, Zou Jian, An Junnan, Zeng Bin, Zheng Yitao, Yang Jiming, Ren Jia
---

# Spot the difference teaching method (SDTM): a game-based observational learning model for clinical skills

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (3 for, 1 mixed) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
SDTM adapts the childhood "spot the difference" game — "a prototypical change blindness task" — to clinical skills training. Teachers predesign difference points (DPs), error-prone points inserted into flawed videos matched to standard videos; trainees watch, mark deficiencies on scoring sheets, then perform and verbally correct the skill, integrating observation learning, PBL, guided learning and peer-assisted teaching. The rationale is that the game doubly activates the right posterior parietal cortex, implicated in imitation, attention and long-term memory encoding.

## Design Implications

### Context
#### Requirements
- Reference standards, either flawless videos or a set of training criteria, are essential elements for SDTM
- Difference points must be discussed and decided by the teaching group before class
#### Constraints
- PBL has situation dependencies, while SDTM does not; SDTM questions are teacher-designed with constant correct answers
- The training process of comparing former and later operation videos differs from the original game

### Target Learners
- first-year surgical residents

### Learning Goals
- basic clinical skills such as history-taking, cardiopulmonary resuscitation, dressing change, disinfection and draping, gowning and gloving

### Claims
- [Sdtm Higher Departmental Rotation Examination Score](../claims/sdtm-higher-departmental-rotation-examination-score.md) [+M]
- [Sdtm Improved History Taking Scores](../claims/sdtm-improved-history-taking-scores.md) [+M]
- [Sdtm Improved Long Term Cmle Practical Skills](../claims/sdtm-improved-long-term-cmle-practical-skills.md) [+M]
- [Sdtm No Short Term Operating Skill Advantage](../claims/sdtm-no-short-term-operating-skill-advantage.md) [~M]

## Patterns Used
- [Error-Embedded Simulation (Room of Horrors)](../patterns/error-embedded-simulation.md): Teachers predesign error-prone difference points planted in flawed videos matched to standard videos; trainees inspect the scenario, detect and document the deficiencies on scoring sheets, then debrief by verbally correcting and re-performing the skill correctly — the pattern's plant-errors/hunt-document/debrief-repractice sequence adapted from a physical room to clinical skills videos

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch the paired videos** (observe): [Observation](../elements/observation.md). Watch the flawed video alongside its matched standard video to take in the skill as demonstrated.
2. **Spot and mark the differences** (detect): [Comparing Cases](../elements/comparing-cases.md). Compare the former and later operation videos to spot the planted difference points and record each deficiency on scoring sheets.
3. **Perform the skill** (practice): [Practice](../elements/practice.md). Perform the clinical skill themselves after the viewing.
4. **Verbally correct and re-perform** (debrief): [Provide Feedback](../elements/provide-feedback.md). Debrief by verbally correcting the deficiencies and re-performing the skill correctly.

## Principles Applied
- [Game-based Learning](../principles/game-based-learning.md)
- [Observation/Shadowing](../principles/observationshadowing.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Yang Liu, Li Wen, Zou Jian, An Junnan, Zeng Bin, Zheng Yitao, Yang Jiming, Ren Jia. (2022). The application of the spot the difference teaching method in clinical skills training for residents. BMC Medical Education. https://doi.org/10.1186/s12909-022-03612-3
