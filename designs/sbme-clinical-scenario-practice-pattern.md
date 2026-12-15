---
type: design
id: sbme-clinical-scenario-practice-pattern
title: Clinical-scenario simulation practice with web-based preview and teacher-guided debriefing
description: "This lesson-level pattern replaces demonstration-first practice with scenario-based simulation: students preview content via web-based learning, then practice clinical operations on molds or a human phantom within cli..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-08
sources:
  - id: wang-s-2021
    resource: "https://doi.org/10.1097/MD.0000000000025982"
    title: "Wang S, Ren X, Ye J, Wang W, Huang H, Qin C. (2021). Exploration of simulation-based medical education for undergraduate students. Medicine. https://doi.org/10.1097/MD.0000000000025982"
    author: Wang S, Ren X, Ye J, Wang W, Huang H, Qin C
---

# Clinical-scenario simulation practice with web-based preview and teacher-guided debriefing

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
This lesson-level pattern replaces demonstration-first practice with scenario-based simulation: students preview content via web-based learning, then practice clinical operations on molds or a human phantom within clinical scenarios, discussing and deciding the next action while the teacher guides them to find, think about, and solve problems themselves. The article states that "The practice began with clinical scenarios, in which the teacher added the content of practice," and that the "Muke." app was interspersed throughout the whole SBME process. Four printed cases (wound closure, infected dressing change, drainage-tube removal, CPR) each pair training items such as aseptic concept, doctor–patient communication, and teamwork with a preparation and teaching process ending in discussion and feedback.

## Design Implications

### Context
#### Requirements
- A clinical teacher leads each session of about 10 students
- Web-based preview material (the Muke app) available between study and practice sessions
- Molds or a human phantom for the clinical operations
- Debriefing and feedback after practice
#### Constraints
- The article notes standard assessment tools for SBME are still missing and a uniform measurement way is full of limitations

### Target Learners
- Undergraduate junior medical students learning surgery

### Learning Goals
- Surgical practical operation skills
- Aseptic concept
- Doctor–patient communication
- Humanistic care
- Teamwork

### Claims
- [Sbme Improves Practical Operation Scores](../claims/sbme-improves-practical-operation-scores.md) [+M]
- [Sbme Lost Points Humanistic Care Communication](../claims/sbme-lost-points-humanistic-care-communication.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): Structuring each session as a prepare–practice–reflect arc: web-based preview and per-case preparation orient students, they enact clinical scenarios on molds/phantom while discussing and deciding next actions, and the teacher closes with guided debriefing and feedback

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Web-based preview** (Orient): no wiki element named. Preview content via the Muke app between study and practice sessions.
2. **Per-case preparation** (Prepare): no wiki element named. Work through four printed cases that pair training items with a preparation and teaching process.
3. **Scenario simulation practice** (Enact): [Simulation](../elements/simulation.md). Practice clinical operations on molds or a human phantom within clinical scenarios, discussing and deciding the next action while the teacher guides them.
4. **Guided debriefing** (Reflect): [Debrief](../elements/debrief.md). Close the session with teacher-guided debriefing and feedback after practice.

## Principles Applied
- [Debriefing](../principles/debriefing.md)

## Related Designs

- [Four-area web-based simulation lesson structure: pre-learning, pre-briefing, simulation, debriefing](four-area-web-sim-pfa-lesson-structure.md)
- [BOPPPS lesson pattern integrating standardized-patient role-play, group-rotated examination, and ECG interpretation](boppps-scenario-simulation-lesson-pattern.md)
- [Simulation session structure pairing 20-minute hands-on CBL practice with a 20-minute DwGJ roundtable debriefing](dwgj-cbl-simulation-session-structure.md)
- [Sim + LBL four-phase hybrid lesson pattern: preparation, scenario simulation, structured feedback, and post-session assessment](sim-lbl-four-phase-hybrid-pattern.md)

## Examples
-

## Key Sources
- Wang S, Ren X, Ye J, Wang W, Huang H, Qin C. (2021). Exploration of simulation-based medical education for undergraduate students. Medicine. https://doi.org/10.1097/MD.0000000000025982
