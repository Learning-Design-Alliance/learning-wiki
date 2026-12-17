---
type: design
id: four-phase-simulation-cbl-session-design-cpr
title: Four-phase simulation-with-CBL session design for CPR training
description: "The article describes a reusable session structure designed in accordance with the Healthcare Simulation Standards of Best Practice, comprising \"pre-simulation preparation\", \"role allocation and team formation\", \"scen..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: zhang-li-dan-2026
    resource: "https://doi.org/10.1186/s12909-026-09050-9"
    title: "Zhang Li-dan, Wang Li, Chen Zhuang-gui, Wu He-yan, Nie Xing, Li Zhen, Zhang Chao-jie, Ye Xiao-ting, Chen Hua-bao, Tang Yan-lai, Chen Chun, Xu Ling-ling. (2026). Effectiveness of situational simulation and case-based learning in pediatric intern cardiopulmonary resuscitation training: a pilot study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09050-9"
    author: Zhang Li-dan, Wang Li, Chen Zhuang-gui, Wu He-yan, Nie Xing, Li Zhen, Zhang Chao-jie, Ye Xiao-ting, Chen Hua-bao, Tang Yan-lai, Chen Chun, Xu Ling-ling
---

# Four-phase simulation-with-CBL session design for CPR training

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article describes a reusable session structure designed in accordance with the Healthcare Simulation Standards of Best Practice, comprising "pre-simulation preparation", "role allocation and team formation", "scenario facilitation", and "structured debriefing". Clinical decision points are embedded at key procedural steps, roles rotate systematically, and each simulation cycle is followed by peer feedback and facilitator-guided reflection. The article uses this pattern to deliver case-based CPR training to pediatric interns.

## Design Implications

### Context
#### Requirements
- A full-scale pediatric simulator providing real-time vital-sign feedback and a standardized clinical scenario, with the same instructor team delivering sessions
#### Constraints
- The authors note the single-center design restricts generalizability and that simulated scenarios may have introduced participant bias, limiting ecological validity

### Target Learners
- pediatric interns (postgraduate medical trainees)

### Learning Goals
- pediatric CPR clinical skills
- teamwork and role coordination
- clinical reasoning and decision-making

### Claims
- [Simulation Cbl Higher Hands On Cpr Scores Pediatric Interns](../claims/simulation-cbl-higher-hands-on-cpr-scores-pediatric-interns.md) [+M]
- [Simulation Cbl Higher Bag Valve Mask Ventilation Scores](../claims/simulation-cbl-higher-bag-valve-mask-ventilation-scores.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): running each pediatric CPR session as pre-simulation preparation (including role allocation), real-time scenario facilitation with clinical decision points, and a structured debriefing with peer feedback and facilitator-guided reflection

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-simulation preparation** (prepare): no wiki element named. Starts each pediatric CPR session with pre-simulation preparation before the scenario runs.
2. **Role allocation and team formation** (organize): [Differentiated Team Roles](../elements/differentiated-team-roles.md). Forms teams and assigns distinct roles that rotate systematically across simulation cycles.
3. **Scenario facilitation** (enact): [Simulation](../elements/simulation.md). Facilitates the real-time CPR scenario with clinical decision points embedded at key procedural steps.
4. **Structured debriefing** (reflect): [Debrief](../elements/debrief.md). Follows each simulation cycle with a structured debriefing of peer feedback and facilitator-guided reflection.

## Related Designs

- [Simulation session structure pairing 20-minute hands-on CBL practice with a 20-minute DwGJ roundtable debriefing](dwgj-cbl-simulation-session-structure.md)
- [PAL simulation curriculum pattern: four-stage course with team grouping, clinical observation, reverse-selection lesson plan development, and peer-facilitated simulation drills](pal-simulation-four-stage-reverse-selection-pattern.md)
- [Four-stage S-PBL session pattern: task performance plans, persona modeling and group discussion, role-play or simulation, and reflection journals](spbl-four-stage-session-structure.md)
- [OFC+CBL three-stage flipped structure with scenario videos, small-group discussion, reflection, and structured debriefing](ofc-cbl-four-element-reasoning-pattern.md)

## Examples
-

## Key Sources
- Zhang Li-dan, Wang Li, Chen Zhuang-gui, Wu He-yan, Nie Xing, Li Zhen, Zhang Chao-jie, Ye Xiao-ting, Chen Hua-bao, Tang Yan-lai, Chen Chun, Xu Ling-ling. (2026). Effectiveness of situational simulation and case-based learning in pediatric intern cardiopulmonary resuscitation training: a pilot study. BMC Medical Education. https://doi.org/10.1186/s12909-026-09050-9
