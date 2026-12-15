---
type: design
id: feedback-history-llm-contribution-tracking
title: Feedback History interface with LLM contribution tracking and draft management
description: The Teacher Dashboard includes a Feedback History interface providing a comprehensive log of all feedback sent to each student.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: alvaro-becerra-2026
    resource: "https://orcid.org/0009-0003-7793-2682"
    title: "Alvaro Becerra, Alejandra Palma and Ruth Cobos. (2026). AICoFe: Implementation and Deployment of an AI-Based Collaborative Feedback System for Higher Education. LASI Spain 26: Learning Analytics Summer Institute Spain 2026. https://orcid.org/0009-0003-7793-2682"
    author: Alvaro Becerra, Alejandra Palma and Ruth Cobos
---

# Feedback History interface with LLM contribution tracking and draft management

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The Teacher Dashboard includes a Feedback History interface providing a comprehensive log of all feedback sent to each student. For each entry it displays "a visual legend indicating the proportion of content contributed by each LLM", as well as the extent to which the teacher modified or curated the AI-generated text before sending it. This transparency mechanism lets teachers reflect on their own curation patterns and provides a data source for analysing teacher mediation at scale. The interface also supports saving intermediate drafts.

## Design Implications

### Context
#### Requirements
- Requires logging of each feedback entry's LLM provenance and teacher edits, and draft storage across sessions
#### Constraints
- 

### Target Learners
- higher education teachers reviewing their feedback curation practice

### Learning Goals
- reflection on teacher mediation patterns
- analysis of the role of teacher mediation in feedback

### Claims
- Teacher In The Loop Feedback Mediation [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Curate & send feedback** (curate): [Provide Feedback](../elements/provide-feedback.md). The teacher modifies and curates the AI-generated text before sending feedback to each student, saving intermediate drafts.
2. **Review feedback history** (review): [Review](../elements/review.md). The teacher reviews the comprehensive log of feedback sent to each student, with each LLM's contribution shown, to reflect on their own curation patterns.
3. **Analyse mediation at scale** (analyse): [Data Analysis](../elements/data-analysis.md). The feedback history serves as a data source for analysing teacher mediation at scale.

## Related Designs

- [AI teaching technology stack: dashboard, reinforcement-learning feedback, and LLM-based semantic assessment](ai-teaching-tech-stack-dash-pytorch-qwen.md)

## Examples
-

## Key Sources
- Alvaro Becerra, Alejandra Palma and Ruth Cobos. (2026). AICoFe: Implementation and Deployment of an AI-Based Collaborative Feedback System for Higher Education. LASI Spain 26: Learning Analytics Summer Institute Spain 2026. https://orcid.org/0009-0003-7793-2682
