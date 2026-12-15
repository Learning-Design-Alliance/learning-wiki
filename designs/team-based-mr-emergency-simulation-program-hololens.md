---
type: design
id: team-based-mr-emergency-simulation-program-hololens
title: Team-based mixed reality emergency simulation program using four HoloLens devices
description: "A team-based emergency nursing simulation program in which \"responses in CPR situations simultaneously using four HoloLens devices\" are enabled, with learners assigned roles in advance and practicing in groups of four."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: choi-m-j-2024
    resource: "https://doi.org/10.1371/journal.pone.0299832"
    title: "Choi M-J, Kim K-J (2024) Effects of team-based mixed reality simulation program in emergency situations. PLoS ONE 19(2): e0299832. https://doi.org/10.1371/journal.pone.0299832"
    author: Choi M-J, Kim K-J
---

# Team-based mixed reality emergency simulation program using four HoloLens devices

> **Design** · [All designs](index.md)
> **Evidence** · 5 claims (4 for, 1 against) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
A team-based emergency nursing simulation program in which "responses in CPR situations simultaneously using four HoloLens devices" are enabled, with learners assigned roles in advance and practicing in groups of four. Shared content "visible to all four trainees" lets participants communicate freely during the simulation. Sessions move through orientation, pre-briefing, AR-based pre-learning, team scenario practice with MR operation, and individual and team debriefing; content was validated by an expert panel.

## Design Implications

### Context
#### Requirements
- Content validated by expert scoring with a "Content Validity Index (CVI) of .80 or higher for all questions"
- Learners assigned roles in advance and practicing in groups of four
- Instructors with clinical expertise from "more than 15 sessions of MR and emergency nursing simulation training experiences"
#### Constraints
- "insufficient precedent research to establish reliability and effectiveness due to technical constraints in applying MR-based simulation"
- Long-term effects and practical applicability of the intervention in emergency situations not yet assessed

### Target Learners
- Clinical nurses at tertiary general hospitals

### Learning Goals
- Cardiopulmonary resuscitation emergency response
- Team communication and role performance in emergencies

### Claims

- [Mr Team Cpr Simulation Critical Thinking Increase](../claims/mr-team-cpr-simulation-critical-thinking-increase.md) [+M]
- [Mr Team Cpr Simulation Learning Transfer Motivation](../claims/mr-team-cpr-simulation-learning-transfer-motivation.md) [+M]
- [Mr Team Cpr Simulation Communication Confidence Increase](../claims/mr-team-cpr-simulation-communication-confidence-increase.md) [+M]
- [Mr Team Cpr Simulation Learning Immersion Increase](../claims/mr-team-cpr-simulation-learning-immersion-increase.md) [+M]
- [No significant difference in communication clarity between the MR simulation group and the written-material control group](../claims/mr-team-cpr-simulation-communication-clarity-null.md) [-W]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring each MR team CPR session as pre-briefing on roles and scenario, team enactment of the emergency case across four HoloLens devices, then individual and team debriefing

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Orientation** (orients): no wiki element named. Opens the session by orienting the four-trainee team to the MR simulation setup.
2. **Pre-briefing** (prepares): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Briefs each team on their assigned roles and the emergency scenario before practice.
3. **AR-based pre-learning** (pre-teaches): no wiki element named. Has learners pre-learn the CPR content through AR before the team scenario.
4. **Team scenario practice** (enacts): [Simulation](../elements/simulation.md). Has the team respond to the CPR emergency together, with content visible to all four trainees on their HoloLens devices.
5. **Individual and team debriefing** (reflects): [Debrief](../elements/debrief.md). Reviews the enacted emergency case with each learner individually and with the team.

## Related Designs
- 

## Examples
-

## Key Sources
- Choi M-J, Kim K-J (2024) Effects of team-based mixed reality simulation program in emergency situations. PLoS ONE 19(2): e0299832. https://doi.org/10.1371/journal.pone.0299832
