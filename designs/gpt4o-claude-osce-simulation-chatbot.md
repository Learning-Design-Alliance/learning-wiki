---
type: design
id: gpt4o-claude-osce-simulation-chatbot
title: Multi-layered GPT-4o/Claude 3.5 Sonnet OSCE simulation chatbot with automated scoring and text feedback
description: A proprietary educational AI chatbot combining GPT-4o and Claude 3.5 Sonnet in a multi-layered architecture, used as the experimental training tool in the pilot RCT.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: lee-hye-yoon-2025
    resource: "https://doi.org/10.1186/s12909-025-08308-y"
    title: "Lee Hye-Yoon, Kim Jundong, Choi Hyojae, Bae Hyojin, Jeong Aram, Choi Sungyoul, Kim Ji-Hwan, Kim Chang-Eop. (2025). Comparing AI chatbot simulation and peer role-play for OSCE preparation: a pilot randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-08308-y"
    author: Lee Hye-Yoon, Kim Jundong, Choi Hyojae, Bae Hyojin, Jeong Aram, Choi Sungyoul, Kim Ji-Hwan, Kim Chang-Eop
---

# Multi-layered GPT-4o/Claude 3.5 Sonnet OSCE simulation chatbot with automated scoring and text feedback

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A proprietary educational AI chatbot combining GPT-4o and Claude 3.5 Sonnet in a multi-layered architecture, used as the experimental training tool in the pilot RCT. OSCE scenarios were "converted into chart‑style prompts optimized for SP role simulation"; the chatbot acted as a simulated patient, generated natural responses to student inquiries, and after each interview provided "both quantitative scoring and individualized text feedback based on the dialogue". Students practiced dizziness and shoulder pain cases freely without time or attempt restrictions.

## Design Implications

### Context
#### Requirements
- Pre-designed chart-style scenario prompts; a clinical expert supervising sessions; reliable server performance and technical support on standby
#### Constraints
- Students reported inability to implement physical examination, lack of understanding of Korean medicine terminology, absence of real interaction with patients, and scoring speed delay

### Target Learners
- final-year Korean medicine students preparing for OSCE

### Learning Goals
- clinical interview and history taking
- patient education
- clinical reasoning

### Claims
- [Chatbot Usability Strengths Feedback Weaknesses Tkm Speed](../claims/chatbot-usability-strengths-feedback-weaknesses-tkm-speed.md) [+M]
- [Chatbot Tends Higher Patient Education Ppi Shoulder Osce](../claims/chatbot-tends-higher-patient-education-ppi-shoulder-osce.md) [~M]

## Patterns Used
- [Practice with Simulated People](../patterns/practice-with-simulated-people.md): Rehearsing the clinical interview/history-taking performance with an AI chatbot as a simulated patient, running repeated dizziness and shoulder-patient encounters judged by automated OSCE-style scoring with individualized text feedback after each interview, with unrestricted repeat practice

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Case scenario setup** (engage): [Problem Scenario](../elements/problem-scenario.md). OSCE cases are delivered as chart-style prompts that set up the simulated patient encounter.
2. **Simulated patient interview** (practice): [Simulation](../elements/simulation.md). The student conducts the clinical interview while the chatbot answers in the patient role.
3. **Automated scoring** (assess): [Assess performance](../elements/assess-performance.md). After each interview the chatbot scores the student's performance quantitatively.
4. **Individualized feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). The chatbot gives each student text feedback based on their dialogue.
5. **Unrestricted repeat practice** (repeat): [Drill & Practice](../elements/drill-practice.md). Students run dizziness and shoulder pain cases as often as they like with no limits.

## Related Designs
- 

## Examples
-

## Key Sources
- Lee Hye-Yoon, Kim Jundong, Choi Hyojae, Bae Hyojin, Jeong Aram, Choi Sungyoul, Kim Ji-Hwan, Kim Chang-Eop. (2025). Comparing AI chatbot simulation and peer role-play for OSCE preparation: a pilot randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-025-08308-y
