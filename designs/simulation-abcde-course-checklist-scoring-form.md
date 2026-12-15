---
type: design
id: simulation-abcde-course-checklist-scoring-form
title: Four-hour simulation-based ABCDE training course with checklist scoring form and global rating
description: A four-hour simulation-based ABCDE training session within a three-week emergency medicine course, consisting of an introduction, a video demonstration, and six megacode scenarios of intended 12-minute duration run in...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: krogh-charlotte-loumann-2014
    resource: "https://doi.org/10.1155/2014/610591"
    title: "Krogh Charlotte Loumann, Ringsted Charlotte, Kromann Charles B., Rasmussen Maria Birkvad, Todsen Tobias, Jørgensen Rasmus Lundhus, Jacobsen Rikke Borre, Dahl Jørgen B., Konge Lars. (2014). Effect of Engaging Trainees by Assessing Peer Performance: A Randomised Controlled Trial Using Simulated Patient Scenarios. BioMed Research International. https://doi.org/10.1155/2014/610591"
    author: Krogh Charlotte Loumann, Ringsted Charlotte, Kromann Charles B., Rasmussen Maria Birkvad, Todsen Tobias, Jørgensen Rasmus Lundhus, Jacobsen Rikke Borre, Dahl Jørgen B., Konge Lars
---

# Four-hour simulation-based ABCDE training course with checklist scoring form and global rating

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A four-hour simulation-based ABCDE training session within a three-week emergency medicine course, consisting of an introduction, a video demonstration, and six megacode scenarios of intended 12-minute duration run in groups of six trainees on a Resusci-Anne mannequin. The "scoring form included an overall global rating (scale 1–5), where a score ≥ 3 indicated acceptable overall performance." The same checklist was used by the facilitator, peer observers, and the two blinded raters.

## Design Implications

### Context
#### Requirements
- A facilitator from the Centre for Clinical Education, a Resusci-Anne mannequin, videotaping of scenarios, and the checklist scoring form modelled on the advanced life support Cardiac Arrest Scenario test checklist
#### Constraints
- Scenarios covered medical and surgical conditions but included no trauma cases; detailed assessment results were not provided to trainees after scenarios

### Target Learners
- final-year medical students

### Learning Goals
- systematic assessment of critically ill patients using the ABCDE approach

### Claims
- [Peer Assessment Observation Improves In Training Performance](../claims/peer-assessment-observation-improves-in-training-performance.md) [+M]
- [Peer Assessment No Retention Benefit Two Weeks](../claims/peer-assessment-no-retention-benefit-two-weeks.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): sequencing the four-hour session as cognitive introduction (Learn), video expert demonstration (See), mannequin megacode practice (Practice), and checklist scoring against a fixed acceptability standard with a global-rating threshold (Prove)

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Introduction** (orient): no wiki element named. Opens the four-hour ABCDE session within the three-week emergency medicine course.
2. **Video demonstration** (model): [Demonstration](../elements/demonstration.md). Presents a video demonstration of the approach before trainees attempt scenarios.
3. **Megacode scenarios** (practice): [Simulation](../elements/simulation.md). Runs six intended 12-minute megacode scenarios in groups of six trainees on a Resusci-Anne mannequin.
4. **Peer observer scoring** (evaluate peers): [Peer Assessment](../elements/peer-assessment.md). Has peer observers score each scenario on the same checklist as the facilitator.
5. **Global rating** (judge): [Assess performance](../elements/assess-performance.md). Assigns an overall global rating on the scoring form where a score ≥ 3 indicates acceptable overall performance.

## Related Designs
- 

## Examples
-

## Key Sources
- Krogh Charlotte Loumann, Ringsted Charlotte, Kromann Charles B., Rasmussen Maria Birkvad, Todsen Tobias, Jørgensen Rasmus Lundhus, Jacobsen Rikke Borre, Dahl Jørgen B., Konge Lars. (2014). Effect of Engaging Trainees by Assessing Peer Performance: A Randomised Controlled Trial Using Simulated Patient Scenarios. BioMed Research International. https://doi.org/10.1155/2014/610591
