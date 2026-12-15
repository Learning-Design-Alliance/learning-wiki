---
type: design
id: llm-chrome-extension-gradescope-feedback-drafts
title: LLM-backed Chrome extension surfacing AI feedback drafts within Gradescope
description: A lightweight, LLM-backed Chrome extension integrated into the Gradescope grading platform, powered by o4-mini (selected via Bradley-Terry analysis of TA rankings).
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: mahinpei-2026
    resource: "https://arxiv.org/abs/2606.03095"
    title: "Mahinpei, R., Dean, V., Fong, R., Liu, L. T., & Ribeiro, M. H. (2026). AI Assistance for Discretionary Work: Increasing Feedback Provision in Higher Education. arXiv. https://arxiv.org/abs/2606.03095"
    author: "Mahinpei, R., Dean, V., Fong, R., Liu, L. T., & Ribeiro, M. H"
---

# LLM-backed Chrome extension surfacing AI feedback drafts within Gradescope

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A lightweight, LLM-backed Chrome extension integrated into the Gradescope grading platform, powered by o4-mini (selected via Bradley-Terry analysis of TA rankings). After grading, TAs click a "Done Grading" button inserted by the extension; in treatment submissions a personalized AI feedback draft is shown, which TAs "can use the feedback draft as-is, edit it, or ignore it." The extension also logs behavioral data (provision, length, time) and embeds in-situ surveys on draft usage and helpfulness.

## Design Implications

### Context
#### Requirements
- Integration with an existing grading platform (Gradescope)
- A prompt incorporating problem description, instructor solution, grading rubric, and student submission
#### Constraints
- Drafts shown only after grading to reduce over-reliance, per instructor and formative-study input

### Target Learners
- teaching assistants grading written assessments in higher education

### Learning Goals
- increasing personalized feedback provision on student submissions

### Claims
- [Ai Drafts Increase Discretionary Feedback Provision](../claims/ai-drafts-increase-discretionary-feedback-provision.md) [+M]

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): TAs do their own grading before any AI output appears (drafts are deliberately withheld until 'Done Grading' to curb over-reliance), the AI then generates only within its constrained role—a personalized feedback draft built from the rubric, solution, and submission—and the TA critically evaluates it and makes the final decision to send it as-is, edit it, or ignore it

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Grade submission** (assess): [Assess performance](../elements/assess-performance.md). The TA grades the student's written assessment in Gradescope before any draft appears.
2. **Done Grading click** (trigger): no wiki element named. After grading, the TA clicks the button the extension inserts to call up a feedback draft.
3. **Draft surfaced** (surface): no wiki element named. For treatment submissions, the extension displays a personalized AI feedback draft built from the problem, solution, rubric, and submission.
4. **Adopt draft** (adapt): [Provide Feedback](../elements/provide-feedback.md). The TA decides whether the drafted feedback reaches the student unchanged, edited, or not at all.
5. **Log and survey** (measure): no wiki element named. The extension records draft provision, length, and time and surveys the TA in situ on usage and helpfulness.

## Related Designs
- 

## Examples
-

## Key Sources
- Mahinpei, R., Dean, V., Fong, R., Liu, L. T., & Ribeiro, M. H. (2026). AI Assistance for Discretionary Work: Increasing Feedback Provision in Higher Education. arXiv. https://arxiv.org/abs/2606.03095. [doi:10.48550/arxiv.2606.03095](https://doi.org/10.48550/arxiv.2606.03095)
