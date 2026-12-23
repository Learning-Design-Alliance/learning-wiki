---
type: design
id: chatgpt-five-criterion-audit-feedback-protocol
title: Structured five-criterion ChatGPT prompting protocol for AI-generated accessibility-audit feedback
description: "The experimental group generated feedback by pasting their full audit report into ChatGPT (4.0) with a Basic Prompting technique prompt framing the model as \"a university instructor specializing in web accessibility\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: fitsum-gizachew-deriba-2026
    resource: "https://doi.org/10.1007/s10209-025-01268-6"
    title: "Fitsum Gizachew Deriba, Mohammed Saqr, Markku Tukiainen. (2026). Does the impact of GenAI persist in learning? comparing AI and instructor feedback on accessibility. Universal Access in the Information Society. https://doi.org/10.1007/s10209-025-01268-6"
    author: Fitsum Gizachew Deriba, Mohammed Saqr, Markku Tukiainen
---

# Structured five-criterion ChatGPT prompting protocol for AI-generated accessibility-audit feedback

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The experimental group generated feedback by pasting their full audit report into ChatGPT (4.0) with a Basic Prompting technique prompt framing the model as "a university instructor specializing in web accessibility". The prompt required evaluation on five rubric-aligned criteria — objectives clarity, auditing procedure description, WCAG issue identification, practicality of solutions, and report quality — each under its own heading. A fidelity check of 25% of AI reports confirmed rubric alignment.

## Design Implications

### Context
#### Requirements
- Students must paste their full assignment report and follow the provided prompt in a single ChatGPT interaction, submitting the AI feedback with the revised assignment; a brief 20-minute orientation on the tool is provided
#### Constraints
- The protocol was validated in a single web development course at an Ethiopian university with a two-week, eight-hour accessibility seminar preceding the assignment

### Target Learners
- undergraduate computer science students

### Learning Goals
- web accessibility auditing against WCAG principles
- inclusive design evaluation of educational websites

### Claims
- [Ai Feedback Comparable Short Term Accessibility Assignment](../claims/ai-feedback-comparable-short-term-accessibility-assignment.md) [+M]
- [Instructor Feedback Beats Ai Feedback Delayed Accessibility Exam](../claims/instructor-feedback-beats-ai-feedback-delayed-accessibility-exam.md) [-M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Tool orientation** (prepare): [Provide guidance](../elements/provide-guidance.md). Receive a brief 20-minute orientation on the ChatGPT tool before using it for the assignment.
2. **Own audit report** (attempt): no wiki element named. Produce their own full accessibility-audit assignment report before any AI involvement.
3. **Prompted AI feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Paste the full report into ChatGPT with the provided prompt framing the model as a university instructor and requiring evaluation on five rubric-aligned criteria, each under its own heading.
4. **Revise and submit** (submit): [Submission](../elements/submission.md). Revise the assignment in light of the AI feedback and hand in the feedback together with the revised work.

## Related Designs
- 

## Examples
-

## Key Sources
- Fitsum Gizachew Deriba, Mohammed Saqr, Markku Tukiainen. (2026). Does the impact of GenAI persist in learning? comparing AI and instructor feedback on accessibility. Universal Access in the Information Society. https://doi.org/10.1007/s10209-025-01268-6
