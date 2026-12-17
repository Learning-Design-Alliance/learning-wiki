---
type: design
id: pgy2-led-simulation-program-three-scenarios
title: Peer-led simulation program with three calibrated clinical scenarios and debriefing-weighted session structure
description: A one-hour-per-case simulation program for PGY-I residents, taught by volunteer PGY-II residents, built around three scenarios (acute myocardial infarction, multiple injuries, aspiration pneumonia) developed through a...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-09
sources:
  - id: yamamoto-akira-2019
    resource: "https://doi.org/10.1186/s12909-019-1509-y"
    title: "Yamamoto Akira, Obika Mikako, Mandai Yasuhiro, Murakami Taku, Miyoshi Tomoko, Ino Hideo, Kataoka Hitomi, Otsuka Fumio. (2019). Effects on postgraduate-year-I residents of simulation-based learning compared to traditional lecture-style education led by postgraduate-year-II residents: a pilot study. BMC Medical Education. https://doi.org/10.1186/s12909-019-1509-y"
    author: Yamamoto Akira, Obika Mikako, Mandai Yasuhiro, Murakami Taku, Miyoshi Tomoko, Ino Hideo, Kataoka Hitomi, Otsuka Fumio
---

# Peer-led simulation program with three calibrated clinical scenarios and debriefing-weighted session structure

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A one-hour-per-case simulation program for PGY-I residents, taught by volunteer PGY-II residents, built around three scenarios (acute myocardial infarction, multiple injuries, aspiration pneumonia) developed through alpha and beta testing with prior PGY-I input and expert review. Each scenario repeated "case presentation, team discussion, simulation training, and debriefing" (1, 3, 5, and 8 minutes) three times with role rotation, using tools such as SimMan 3G, a monitor, an emergency cart, and a cardiac defibrillator.

## Design Implications

### Context
#### Requirements
- Volunteer PGY-II residents as teaching staff, who received debriefing education before participating
- Scenarios calibrated for difficulty, validity, accuracy, and effectiveness through alpha and beta testing
- Simulation equipment including high-fidelity patient simulators and real equipment
#### Constraints
- Evaluated in a single facility over three one-week orientation periods before clinical practice

### Target Learners
- Postgraduate-year-I medical residents entering clinical practice

### Learning Goals
- Initial evaluation and management of the three scenario conditions
- Reporting to senior doctors
- Team-based acute care roles

### Claims
- [Peer Led Simulation Knowledge Gains Equivalent To Lecture](../claims/peer-led-simulation-knowledge-gains-equivalent-to-lecture.md) [+M]
- [Simulation Group Higher Self Evaluated Competence](../claims/simulation-group-higher-self-evaluated-competence.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): Each scenario session is structured as a fixed arc in which the case presentation and team discussion orient residents to the scenario and their roles, they enact the case in real time on the simulator with role rotation, and the session closes with a debriefing phase that is deliberately weighted longest (8 minutes) to consolidate learning

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Case presentation** (orient): [Problem Scenario](../elements/problem-scenario.md). Presents the clinical scenario to the team as the first step of each scenario arc.
2. **Team discussion** (prepare): [Peer Discussion](../elements/peer-discussion.md). Has the resident team discuss the scenario and their roles before enacting it.
3. **Simulation training** (enact): [Simulation](../elements/simulation.md). Enacts the case in real time on the simulator, repeating the arc three times with role rotation.
4. **Debriefing** (consolidate): [Debrief](../elements/debrief.md). Closes each scenario session with the deliberately longest phase to consolidate learning.

## Principles Applied
- [Debriefing](../principles/debriefing.md)

## Related Designs

- [Standardized acute myocardial infarction scenario script with practical-assessment rubric (File S1)](ami-scenario-script-rubric-file-s1.md)

## Examples
-

## Key Sources
- Yamamoto Akira, Obika Mikako, Mandai Yasuhiro, Murakami Taku, Miyoshi Tomoko, Ino Hideo, Kataoka Hitomi, Otsuka Fumio. (2019). Effects on postgraduate-year-I residents of simulation-based learning compared to traditional lecture-style education led by postgraduate-year-II residents: a pilot study. BMC Medical Education. https://doi.org/10.1186/s12909-019-1509-y
