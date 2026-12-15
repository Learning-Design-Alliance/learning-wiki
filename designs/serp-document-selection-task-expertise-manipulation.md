---
type: design
id: serp-document-selection-task-expertise-manipulation
title: SERP-based document-selection task with scientific-expertise and personal-experiences sources
description: The core experimental material was a simulated Google search result list for each of four target topics (health, sports, or education domains), from which participants ticked checkboxes for documents to read further.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-25
sources:
  - id: cornelia-schoor-2024
    resource: "https://doi.org/10.1037/edu0000849"
    title: "Cornelia Schoor, Jean-François Rouet, and M. Anne Britt (2024). Reading for University or for Myself? Effects of Context and Beliefs about Science on College Students' Document Selection. Journal of Educational Psychology, 116 (3), pp.317-345. https://doi.org/10.1037/edu0000849"
    author: Cornelia Schoor, Jean-François Rouet, and M. Anne Britt
---

# SERP-based document-selection task with scientific-expertise and personal-experiences sources

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The core experimental material was a simulated Google search result list for each of four target topics (health, sports, or education domains), from which participants ticked checkboxes for documents to read further. Per the article, "Four of the relevant documents had a source with scientific expertise (e.g., a professor of a relevant field), while another four had a source with personal experiences (e.g., the head of a support group)", plus two irrelevant titles to conceal the study's intent; SERP order, title-source pairings, and topic order were counterbalanced. The task question (write an overview vs. write an opinion) was manipulated independently from the external context.

## Design Implications

### Context
#### Requirements
- Topics must be addressable by both scientific studies and personal experiences
- Participants must encode the external context scenario before selecting
#### Constraints
- Sources and titles were fictitious, created only for the experiment

### Target Learners
- university students from a German university, mainly teacher education and social science enrollees

### Learning Goals
- document selection and source evaluation for further reading about science

### Claims
- [Prefer Scientific Expertise Sources Over Personal Experiences](../claims/prefer-scientific-expertise-sources-over-personal-experiences.md) [+M]
- [Personal Context Raises Personal Experiences Selection](../claims/personal-context-raises-personal-experiences-selection.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Context encoding** (Sets scenario): [Problem Scenario](../elements/problem-scenario.md). Participants encode the external context scenario before selecting documents.
2. **Document selection** (Evaluates sources): [Resource Evaluation](../elements/resource-evaluation.md). Participants tick checkboxes for documents to read further from a simulated Google search result list.

## Related Designs
- 

## Examples
-

## Key Sources
- Cornelia Schoor, Jean-François Rouet, and M. Anne Britt (2024). Reading for University or for Myself? Effects of Context and Beliefs about Science on College Students' Document Selection. Journal of Educational Psychology, 116 (3), pp.317-345. https://doi.org/10.1037/edu0000849
