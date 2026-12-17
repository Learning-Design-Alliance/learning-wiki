---
type: design
id: closed-loop-mooc-simulation-experiential-model
title: "Closed-loop blended model aligning MOOC theoretical preparation with virtual simulation deliberate practice, framed by Kolb's experiential learning theory"
description: "The article proposes a teaching model combining \"'online MOOC pre–study and virtual simulation experiments' with 'offline classroom guidance and practical hands–on exercises'\" in three stages: pre-class preparation, i..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: zhang-wang-2025
    resource: "https://doi.org/10.1080/10872981.2025.2579396"
    title: "Zhang Wang, Li Zonghuan, Li Pengcheng, Liu Changhuan, Wang Zheng, Liu Yuping, Zhu Lekai, Shi Yulong, Fang Xue, Wang Xinghuan, Xie Zhe, Wang Xin. (2025). MOOC-virtual simulation integration enhances surgical clinical skills: a quasi-experimental study. Medical Education Online. https://doi.org/10.1080/10872981.2025.2579396"
    author: Zhang Wang, Li Zonghuan, Li Pengcheng, Liu Changhuan, Wang Zheng, Liu Yuping, Zhu Lekai, Shi Yulong, Fang Xue, Wang Xinghuan, Xie Zhe, Wang Xin
---

# Closed-loop blended model aligning MOOC theoretical preparation with virtual simulation deliberate practice, framed by Kolb's experiential learning theory

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes a teaching model combining "'online MOOC pre–study and virtual simulation experiments' with 'offline classroom guidance and practical hands–on exercises'" in three stages: pre-class preparation, in-class instruction, and post-class review. The authors describe a "closed–loop model of 'theory → simulation → reflection'" aligned with Kolb's experiential learning cycle, and say the model operationalizes Ericsson's deliberate practice through structured, repetitive, feedback-rich virtual simulation. Unique design features include AI-powered real-time feedback, structured debriefing from simulation analytics, and progressive difficulty scaling.

## Design Implications

### Context
#### Requirements
- Access to a MOOC platform with recorded micro-lecture videos and a virtual simulation experiment platform
- Instructor-led in-class sessions with assessment, demonstration, group practice, and self/peer assessment
#### Constraints
- The authors note MOOCs are predominantly applied to theoretical instruction with few successful hands-on implementations, which the simulation component addresses

### Target Learners
- third-year undergraduate clinical medicine students

### Learning Goals
- basic surgical clinical skills such as asepsis, instrument identification, suturing, and wound debridement

### Claims
- [Mooc Virtual Simulation Higher Clinical Skills Assessment Scores](../claims/mooc-virtual-simulation-higher-clinical-skills-assessment-scores.md) [+M]
- [Doubled Practice Attempts Correlate With Skills Scores](../claims/doubled-practice-attempts-correlate-with-skills-scores.md) [+M]

## Patterns Used
- [Staged Skill Training: Learn–See–Practice–Prove–Do–Maintain](../patterns/staged-skill-training.md): sequencing basic surgical skills training from MOOC cognitive pre-learning through expert demonstration, feedback-rich virtual-simulation practice, skills assessment, and in-class hands-on performance

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class MOOC study** (prepare): [Conceptual Overviews](../elements/conceptual-overviews.md). Studies the theory of basic surgical skills through recorded micro-lecture videos before class.
2. **Expert demonstration** (model): [Demonstration](../elements/demonstration.md). Watches the instructor demonstrate the surgical skill before attempting it.
3. **Virtual simulation practice** (practice): [Simulation](../elements/simulation.md). Repeatedly performs the skill in virtual simulation experiments with progressive difficulty scaling.
4. **Feedback and debrief** (feedback): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Receives AI-powered real-time feedback and structured debriefing drawn from simulation analytics.
5. **Skills assessment** (assess): [Performance-Based Assessment](../elements/performance-based-assessment.md). Demonstrates the surgical skill in a skills assessment to show mastery.
6. **In-class hands-on practice** (perform): [Guided Practice](../elements/guided-practice.md). Performs the skill hands-on in instructor-led group practice with classroom guidance and self/peer assessment.
7. **Post-class review** (reflect): no wiki element named. Reviews and reflects on the practice experience to close the theory–simulation–reflection loop.

## Principles Applied
- [Experiential Learning](../principles/experiential-learning.md)

## Related Designs

- [AI-human collaborative closed-loop teaching model combining virtual-case practice, formative feedback, process data and mentor debriefing](ai-human-collaborative-closed-loop-teaching-model.md)
- [Progressive simulated diagnostic workflow with interpretation before manipulation](progressive-simulated-diagnostic-workflow-pattern.md)

## Examples
-

## Key Sources
- Zhang Wang, Li Zonghuan, Li Pengcheng, Liu Changhuan, Wang Zheng, Liu Yuping, Zhu Lekai, Shi Yulong, Fang Xue, Wang Xinghuan, Xie Zhe, Wang Xin. (2025). MOOC-virtual simulation integration enhances surgical clinical skills: a quasi-experimental study. Medical Education Online. https://doi.org/10.1080/10872981.2025.2579396
