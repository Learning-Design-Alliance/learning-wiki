---
type: design
id: multicomponent-ai-vr-feedback-literacy-intervention
title: Multicomponent AI–VR feedback-literacy intervention configuration with Socratic ChatGPT scaffold and VR clinical scenarios
description: A two-week, four-session intervention combining four VR clinical scenarios (selected in consultation with a cardiologist) with ChatGPT-5.1 Auto configured through a fixed standardized prompt to adopt a Socratic dialog...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: sadegh-2026
    resource: "https://doi.org/10.1186/s12909-026-10500-7"
    title: "Sadegh, T., Mohammadi, M., Jahani, J., & Salimi, G. (2026). Effects of AI- and VR-supported multicomponent learning intervention configurations on supervisor-rated feedback-literacy behaviors in medical students: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-10500-7"
    author: "Sadegh, T., Mohammadi, M., Jahani, J., & Salimi, G"
---

# Multicomponent AI–VR feedback-literacy intervention configuration with Socratic ChatGPT scaffold and VR clinical scenarios

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A two-week, four-session intervention combining four VR clinical scenarios (selected in consultation with a cardiologist) with ChatGPT-5.1 Auto configured through a fixed standardized prompt to adopt a Socratic dialogue approach that encourages students to articulate reasoning, examine assumptions, and reflect on decision-making without giving correct answers immediately. Two configurations were tested: AI–VR (individual performance across all four scenarios) and AI–VR+peer (dyads alternating performer and observer roles with structured peer–AI dialogue via a shared group chat). AI and VR were integrated at the pedagogical level rather than through technical integration.

## Design Implications

### Context
#### Requirements
- A preparatory 1.5-hour workshop on feedback literacy principles precedes the VR scenarios
- ChatGPT receives only student-entered text and has no access to VR performance data
#### Constraints
- ChatGPT responses are based solely on student-entered text rather than objective performance data from the simulation; quality and consistency of individual AI interactions were not formally analyzed

### Target Learners
- fourth-year medical students transitioning to clinical clerkships

### Learning Goals
- feedback-literacy behaviors including seeking, interpreting, and acting on feedback

### Claims
- [Ai Vr Interventions Outperform Control Socfl](../claims/ai-vr-interventions-outperform-control-socfl.md) [+M]
- [Ai Vr Configurations Not Different Socfl](../claims/ai-vr-configurations-not-different-socfl.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Feedback-literacy workshop** (prepare): [Provide guidance](../elements/provide-guidance.md). Precedes the VR scenarios with a 1.5-hour workshop on feedback literacy principles.
2. **VR clinical scenario** (perform): [Problem Scenario](../elements/problem-scenario.md). Students perform clinical scenarios in VR, individually or as the dyad's performer.
3. **Socratic ChatGPT dialogue** (scaffold): [Structured Questioning](../elements/structured-questioning.md). ChatGPT questions students to elicit reasoning and assumptions without giving correct answers.
4. **Peer–AI dialogue** (collaborate): no wiki element named. Dyad partners take the observer role and hold structured peer–AI dialogue in a shared group chat.

## Related Designs
- 

## Examples
-

## Key Sources
- Sadegh, T., Mohammadi, M., Jahani, J., & Salimi, G. (2026). Effects of AI- and VR-supported multicomponent learning intervention configurations on supervisor-rated feedback-literacy behaviors in medical students: a randomized controlled trial. BMC Medical Education. https://doi.org/10.1186/s12909-026-10500-7
