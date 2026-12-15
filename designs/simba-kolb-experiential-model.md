---
type: design
id: simba-kolb-experiential-model
title: "SIMBA model: simulation via instant messaging grounded in Kolb's experiential learning theory and Kern's six-step curriculum framework"
description: "SIMBA (Simulation via Instant Messaging for Bedside Application) is a simulation-based learning model that \"leverages simulation gaming and Kolb's experiential learning theory to enhance the educational experience\", u..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: palanichamy-swetha-2025
    resource: "https://doi.org/10.1016/j.clinme.2025.100524"
    title: "Palanichamy Swetha, Malhotra Kashish, Sin Yun S, Philip Nevil C, Arshad Amynta, Balakrishnan Harshin, Johal Haneesh, Kauser-Malik Saima, Khan Sahrish, Moodalbyle Shreyas, Elhariry Maiar, Narayanan Lakshmi, Kempegowda Punith, DEVI Collaboration. (2025). Co-creation and delivery of a simulation-based learning model for locally employed doctors: Findings from the SIMBA-LED study. Clinical Medicine 25(6). https://doi.org/10.1016/j.clinme.2025.100524"
    author: Palanichamy Swetha, Malhotra Kashish, Sin Yun S, Philip Nevil C, Arshad Amynta, Balakrishnan Harshin, Johal Haneesh, Kauser-Malik Saima, Khan Sahrish, Moodalbyle Shreyas, Elhariry Maiar, Narayanan Lakshmi, Kempegowda Punith, DEVI Collaboration
---

# SIMBA model: simulation via instant messaging grounded in Kolb's experiential learning theory and Kern's six-step curriculum framework

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
SIMBA (Simulation via Instant Messaging for Bedside Application) is a simulation-based learning model that "leverages simulation gaming and Kolb's experiential learning theory to enhance the educational experience", using widely available digital platforms (WhatsApp and Zoom) for flexible, cost-effective, remote delivery of realistic clinical scenarios. In this study the model was adapted through "Kern et al's six-step curriculum development framework", a systematic approach for creating high-quality healthcare training curricula, in which stakeholder and participant interviews informed an LED-specific intervention. The model is presented as scalable and accessible for learners balancing clinical duties with limited protected teaching time.

## Design Implications

### Context
#### Requirements
- Anonymised, consultant-validated case transcripts; trained moderators; structured pre-, during- and post-session survey and feedback mechanisms
#### Constraints
- Unlike resource-intensive, in-person simulation models, SIMBA is explicitly positioned as a remote, instant-messaging format; the article notes future iterations could incorporate AI-driven feedback, adaptive learning pathways and augmented reality features

### Target Learners
- Healthcare professionals in postgraduate medical settings, here LEDs including IMGs

### Learning Goals
- Improving knowledge, confidence and skills in managing acute medical scenarios

### Claims
- [Led Education Support Gap Protected Time](../claims/led-education-support-gap-protected-time.md) [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): running its remote WhatsApp/Zoom clinical scenarios as simulation sessions that orient learners beforehand, immerse them in a moderated live case, and close with structured post-session reflective feedback, per its Kolb-grounded pre-/during-/post-session structure

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-session survey** (baseline): no wiki element named. Learners complete a structured pre-session survey before the scenario begins.
2. **Instant-message simulation** (experience): [Simulation](../elements/simulation.md). Learners work through a realistic clinical scenario remotely over WhatsApp, supported by trained moderators.
3. **Post-session survey and feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Learners complete a post-session survey and feedback mechanism after the simulated scenario.

## Principles Applied
- [Experiential Learning](../principles/experiential-learning.md)

## Related Designs
- Simba Led Programme

## Examples
-

## Key Sources
- Palanichamy Swetha, Malhotra Kashish, Sin Yun S, Philip Nevil C, Arshad Amynta, Balakrishnan Harshin, Johal Haneesh, Kauser-Malik Saima, Khan Sahrish, Moodalbyle Shreyas, Elhariry Maiar, Narayanan Lakshmi, Kempegowda Punith, DEVI Collaboration. (2025). Co-creation and delivery of a simulation-based learning model for locally employed doctors: Findings from the SIMBA-LED study. Clinical Medicine 25(6). https://doi.org/10.1016/j.clinme.2025.100524
