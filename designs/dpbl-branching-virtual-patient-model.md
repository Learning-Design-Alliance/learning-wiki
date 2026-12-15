---
type: design
id: dpbl-branching-virtual-patient-model
title: "Decision-PBL (D-PBL): branching virtual patient cases with structured debate at management decision points"
description: D-PBL is a variant of problem-based learning that replaces linear paper cases with Web-based branching virtual patients.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-10
sources:
  - id: poulton-t-2014
    resource: "https://doi.org/10.2196/jmir.3748"
    title: "Poulton T, Ellaway RH, Round J, Jivram T, Kavia S, Hilton S. (2014). Exploring the Efficacy of Replacing Linear Paper-Based Patient Cases in Problem-Based Learning With Dynamic Web-Based Virtual Patients: Randomized Controlled Trial. Journal of Medical Internet Research. https://doi.org/10.2196/jmir.3748"
    author: Poulton T, Ellaway RH, Round J, Jivram T, Kavia S, Hilton S
---

# Decision-PBL (D-PBL): branching virtual patient cases with structured debate at management decision points

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
D-PBL is a variant of problem-based learning that replaces linear paper cases with Web-based branching virtual patients. As the article describes it, "A D-PBL virtual patient case is designed as a series of interconnected nodes, each of which is presented as a Web page", with some nodes offering multiple paths so learners "choose which path they will follow" and experience the consequences of their decisions. The facilitator encourages learners to consider and debate alternative courses of action at each decision point before the group takes a majority-vote path. The model keeps the traditional small-group PBL structure (6-8 learners, weekly face-to-face sessions, independent research) and differs only in the dynamic case medium and the decision debates.

## Design Implications

### Context
#### Requirements
- Web-based virtual patient delivery so scenarios respond dynamically and independently to different learner groups and paths are logged centrally
- Cases written and tested under formal scenario-construction guidelines so all paths engender equivalent learning opportunities
- Facilitators who stimulate debate around predefined choices at decision points
#### Constraints
- Suited to learners who already have some PBL experience and sufficient clinical knowledge to tackle patient management problems
- Options appear only after preceding case steps have been fully discussed

### Target Learners
- midstage undergraduate medical students (graduate entry)

### Learning Goals
- clinical decision making and patient management
- integration of biomedical knowledge through PBL

### Claims
- [Dpbl Outperforms Linear Pbl Related Exam Questions](../claims/dpbl-outperforms-linear-pbl-related-exam-questions.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Enter the virtual patient case** (situate): [Problem Scenario](../elements/problem-scenario.md). Work through a branching virtual patient case presented as interconnected web pages.
2. **Discuss the case step** (explore): [Peer Discussion](../elements/peer-discussion.md). Discuss the current case step fully in the small group before any options are offered.
3. **Research independently** (investigate): no wiki element named. Carry out independent research between the weekly face-to-face small-group sessions.
4. **Debate alternative actions** (argue): [Justification & Argumentation](../elements/justification-argumentation.md). Consider and debate alternative courses of action at each decision point, prompted by the facilitator.
5. **Vote on the path** (decide): [Collaborative Decision-Making](../elements/collaborative-decision-making.md). Take a majority vote to settle on the group's course of action.
6. **Follow the chosen branch** (experience): [Hypertext Navigation](../elements/hypertext-navigation.md). Move along the selected path to the next node and live with the consequences of the decision.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs
- Problem Based Learning

## Examples
-

## Key Sources
- Poulton T, Ellaway RH, Round J, Jivram T, Kavia S, Hilton S. (2014). Exploring the Efficacy of Replacing Linear Paper-Based Patient Cases in Problem-Based Learning With Dynamic Web-Based Virtual Patients: Randomized Controlled Trial. Journal of Medical Internet Research. https://doi.org/10.2196/jmir.3748
