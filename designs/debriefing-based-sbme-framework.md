---
type: design
id: debriefing-based-sbme-framework
title: Debriefing-based simulation-based medical education as a structured three-phase reflective training model
description: "Debriefing-based SBME is described as \"a novel teaching model and feedback mechanism in which guided, reflective discussions are conducted in a psychologically safe environment following training sessions.\" Simulation..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: zhu-p-2025
    resource: "https://doi.org/10.1097/MD.0000000000044031"
    title: "Zhu P, He Y, Jiang B, Tan C, Wang B, Xia L, Lu R, Zhao P, Huang B. (2025). Enhancing clinical skills education through scenario-based simulation with debriefing: A randomized controlled study on bone marrow aspiration training. Medicine 2025;104:34(e44031). https://doi.org/10.1097/MD.0000000000044031"
    author: Zhu P, He Y, Jiang B, Tan C, Wang B, Xia L, Lu R, Zhao P, Huang B
---

# Debriefing-based simulation-based medical education as a structured three-phase reflective training model

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
Debriefing-based SBME is described as "a novel teaching model and feedback mechanism in which guided, reflective discussions are conducted in a psychologically safe environment following training sessions." Simulation-based medical education is a structured methodology comprising 3 phases: briefing, scenario facilitation, and debriefing, with debriefing recognized as the most critical and challenging component. It emphasizes structured post-simulation reflection to bridge theory and practice, reviewing the training process to identify gaps between performance and expected goals and enabling targeted improvements in clinical competency.

## Design Implications

### Context
#### Requirements
- Trained instructors conducting debriefing uniformly to ensure consistency of instructional feedback
- A psychologically safe reflective environment following training sessions
#### Constraints
- In the reported implementation, the debriefing lasted approximately 30 minutes within an approximately 90-minute session

### Target Learners
- undergraduate clinical medicine students

### Learning Goals
- procedural clinical skills (bone marrow aspiration)
- clinical reasoning
- communication
- teamwork

### Claims
- [Debriefing Simulation Higher Theoretical Posttest](../claims/debriefing-simulation-higher-theoretical-posttest.md) [+M]
- [Debriefing Simulation Higher Practical Skills](../claims/debriefing-simulation-higher-practical-skills.md) [+M]
- [Debriefing Simulation Higher Osce](../claims/debriefing-simulation-higher-osce.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structures each simulation session for undergraduate clinical medicine students as the fixed three-phase arc of briefing, scenario facilitation, and debriefing, with a ~30-minute structured reflective debrief in a psychologically safe environment to close gaps between performance and goals in bone marrow aspiration training

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Briefing** (orient): [Prebriefing](../elements/prebriefing.md). Briefs learners at the start of each simulation session.
2. **Scenario facilitation** (enact): [Simulation](../elements/simulation.md). Facilitates the training scenario in which students practice bone marrow aspiration.
3. **Debriefing** (reflect): [Debrief](../elements/debrief.md). Conducts a ~30-minute structured reflective debrief in a psychologically safe environment to close gaps between performance and goals.

## Related Designs
- 

## Examples
-

## Key Sources
- Zhu P, He Y, Jiang B, Tan C, Wang B, Xia L, Lu R, Zhao P, Huang B. (2025). Enhancing clinical skills education through scenario-based simulation with debriefing: A randomized controlled study on bone marrow aspiration training. Medicine 2025;104:34(e44031). https://doi.org/10.1097/MD.0000000000044031
