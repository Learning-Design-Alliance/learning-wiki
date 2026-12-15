---
type: design
id: multi-level-practice-teaching-system
title: "Multi-level practice teaching system: linked lab experiments, team course projects, contests/certification/research projects, and graduation practice"
description: "Because object-oriented programming \"has lots of knowledge points and wide applications\", the authors set up a multi-level practice system with four stages."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: guowu-yuan-2021
    resource: "https://doi.org/10.1109/TMI.2021.3068404"
    title: "Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao. (2021). Teaching Reform and Exploration on Object-Oriented Programming. https://doi.org/10.1109/TMI.2021.3068404"
    author: Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao
---

# Multi-level practice teaching system: linked lab experiments, team course projects, contests/certification/research projects, and graduation practice

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
Because object-oriented programming "has lots of knowledge points and wide applications", the authors set up a multi-level practice system with four stages. Lab-room experiments verify each knowledge point while being deliberately connected so that "the back experiments are to perfect the front experiments, and eventually students can get a small application system". Course projects are "slightly larger and difficult topics" completed by teams of 3~5 students who present their work for comprehensive evaluation. Students then enter programming contests (ACM, Baidu star, TopCoder, Oracle Think Quest), the China Rank Certificate Test, and undergraduate research projects, and finally do graduation practice in software companies.

## Design Implications

### Context
#### Requirements
- Experiment content designed with front-to-back association so exercises accumulate into an application system
- Team organization (3~5 students) with comprehensive evaluation of each team's project presentation
- Training and encouragement structures for contests and certification participation
#### Constraints
- The article states the system's benefits prospectively and reports no measured outcome for it

### Target Learners
- undergraduate computer science majors across all four years

### Learning Goals
- comprehensive practical and innovative programming ability beyond isolated knowledge points

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Lab experiments** (verify): [Practice](../elements/practice.md). Verify each knowledge point through linked experiments where later ones perfect earlier ones into a small application system.
2. **Team course project** (apply): [Application](../elements/application.md). Complete slightly larger and difficult topics in teams of 3~5 and present the work for comprehensive evaluation.
3. **Contests, certification, research** (benchmark): no wiki element named. Enter programming contests, take the China Rank Certificate Test, and join undergraduate research projects.
4. **Graduation practice** (transition): [Application of Knowledge](../elements/application-of-knowledge.md). Do graduation practice in software companies.

## Related Designs
- 

## Examples
-

## Key Sources
- Guowu Yuan, Bing Kong, Haiyan Ding, Jixian Zhang, Yang Zhao. (2021). Teaching Reform and Exploration on Object-Oriented Programming. https://doi.org/10.1109/TMI.2021.3068404
