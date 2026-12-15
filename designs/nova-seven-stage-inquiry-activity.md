---
type: design
id: nova-seven-stage-inquiry-activity
title: "Seven-stage ChatGPT-mediated inquiry cycle: obtain simulated data, analyze, solve problems, confirm with the chatbot, plenary discussion"
description: "The NOVA activity is structured as a seven-stage cycle: teacher introduction, virtual data collection from the chatbot, three problem-solving stages (verifying Kepler's third law, graphical and algebraic determination..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: jorge-pinochet-2025
    resource: "https://arxiv.org/abs/2507.08195"
    title: "Jorge Pinochet. (2025). Networked Observatory for Virtual Astronomy (NOVA): Teaching astronomy with AI. https://arxiv.org/abs/2507.08195"
    author: Jorge Pinochet
---

# Seven-stage ChatGPT-mediated inquiry cycle: obtain simulated data, analyze, solve problems, confirm with the chatbot, plenary discussion

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The NOVA activity is structured as a seven-stage cycle: teacher introduction, virtual data collection from the chatbot, three problem-solving stages (verifying Kepler's third law, graphical and algebraic determination of stellar mass), a confirmation stage returning to NOVA, and a closing plenary. The article writes that "in Stage 6, they must return to NOV A to compare their own results with the solutions to the posed problems; and in Stage 7, the activity concludes with a plenary discussion." The activity is written in Student Worksheet format with group discussion questions at each stage.

## Design Implications

### Context
#### Requirements
- ChatGPT account access (single projected account or one computer per student/group)
- students familiar with spreadsheets
#### Constraints
- The author reports the second option, each student or group using their own computer, works best because it provides greater richness and diversity of results

### Target Learners
- high school students working in small groups

### Learning Goals
- hypothesis formulation and testing
- data analysis and graphing
- verifiable conclusion drawing

### Claims
- 

## Patterns Used
- [Staged Inquiry Cycle](../patterns/staged-inquiry-cycle.md): The seven-stage activity runs the inquiry arc in its setting: the teacher introduction orients students to the Kepler/stellar-mass problem, groups formulate hypotheses and collect virtual data from the chatbot, work through analysis and problem-solving stages, then confirm conclusions against NOVA solutions and communicate them in a plenary discussion, with the worksheet scaffolding fading teacher control across stages

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Teacher introduction** (orient): [Problem Presentation](../elements/problem-presentation.md). Orients students to the Kepler/stellar-mass problem they will investigate.
2. **Hypotheses and virtual data collection** (investigate): [Simulation](../elements/simulation.md). Groups formulate hypotheses and collect virtual data from the chatbot.
3. **Problem-solving stages** (analyze): [Data Analysis](../elements/data-analysis.md). Groups work through three problem-solving stages, verifying Kepler's third law and determining stellar mass graphically and algebraically.
4. **Confirmation against NOVA** (confirm): [Self-Assessment](../elements/self-assessment.md). Groups return to NOVA to compare their own results with the solutions to the posed problems.
5. **Closing plenary** (discuss): [Class Discussion](../elements/class-discussion.md). The activity concludes with a plenary discussion of the groups' findings.

## Related Designs
- Nova Chatgpt Virtual Observatory

## Examples
-

## Key Sources
- Jorge Pinochet. (2025). Networked Observatory for Virtual Astronomy (NOVA): Teaching astronomy with AI. https://arxiv.org/abs/2507.08195
