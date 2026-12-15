---
type: design
id: five-stage-pedagogical-script-ai-co-creation
title: 5-Stage Pedagogical Script for one-on-one AI co-creation sessions
description: "A structured session protocol tutors follow to move clients from an \"Oracle\" mindset (expecting answers) to a \"Process Partner\" mindset (co-creating solutions)."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: weihao-qu-ling-zheng-chris
    resource: "https://arxiv.org/abs/2608.19164"
    title: "Weihao Qu, Ling Zheng, Chris Buzaid, and Daniel Crawford. 2026. LearnAI: Just-in-Time AI Co-Creation Across Disciplines at a University. https://arxiv.org/abs/2608.19164"
---

# 5-Stage Pedagogical Script for one-on-one AI co-creation sessions

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q1` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A structured session protocol tutors follow to move clients from an "Oracle" mindset (expecting answers) to a "Process Partner" mindset (co-creating solutions). The article states "Sessions followed a structured protocol (Figure 2) designed to shift clients from an 'Oracle' mindset (expecting answers) to a 'Process Partner' mindset (co-creating solutions)," with stages: Problem Framing (5–10 min), Tool-Task Mapping (3–5 min), Iterative Co-Prompting (20–30 min), Deployment & Verification (10–15 min), and Ethical Reflection (3–5 min). Tutors adapt pacing and tool selection to individual clients, and each session ends with a facilitator-verified summary documenting tools used and next steps.

## Design Implications

### Context
#### Requirements
- Tutors withhold tool suggestions until the problem is clearly scoped in Stage 1
- Tutors calibrated by observing two sessions and co-facilitating two before leading independently
- Ethical Reflection reframed as a required session-end checklist because it was the easiest stage to compress
#### Constraints
- Debugging or deployment sometimes consumed the final minutes, making Stage 5 the easiest to compress
- Clients often arrived with vague goals requiring additional scoping time

### Target Learners
- Mixed-ability clients: students, faculty, and staff with self-selected authentic tasks

### Learning Goals
- Prompting as specification, requirement decomposition, output verification, and ethical reflection on AI use

### Claims
- [Oracle To Process Partner Shift](../claims/oracle-to-process-partner-shift.md) [+W]

## Patterns Used
- [Structured AI Prompting Cycle](../patterns/structured-ai-prompting-cycle.md): the Iterative Co-Prompting stage, in which clients craft structured prompts for the AI, evaluate its outputs against their task needs, and refine their prompts or products across repeated cycles

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Problem Framing** (Scoping): [Eliciting Student Thinking](../elements/eliciting-student-thinking.md). The client articulates and scopes their self-selected task before any tools are suggested.
2. **Tool-Task Mapping** (Mapping): no wiki element named. The tutor and client match appropriate AI tools to the framed task.
3. **Iterative Co-Prompting** (Co-creating): [Guided Practice](../elements/guided-practice.md). The client crafts structured prompts, evaluates AI outputs against task needs, and refines across repeated cycles with tutor support.
4. **Deployment & Verification** (Verifying): [Act](../elements/act.md). The client implements the co-created solution and verifies its outputs against their task.
5. **Ethical Reflection** (Reflecting): [Individual Reflection](../elements/individual-reflection.md). The client completes a required session-end checklist reflecting on ethical aspects of their AI use.
6. **Verified Summary** (Documenting): no wiki element named. The session closes with a facilitator-verified summary of tools used and next steps.

## Related Designs
- 

## Examples
-

## Key Sources
- Weihao Qu, Ling Zheng, Chris Buzaid, and Daniel Crawford. 2026. LearnAI: Just-in-Time AI Co-Creation Across Disciplines at a University. https://arxiv.org/abs/2608.19164
