---
type: design
id: didactext-four-phase-model-as-prompting-scaffold
title: Didactext model as a prompting scaffold
description: "Didactext describes academic writing in \"four recursive phases: knowledge access, planning, production, and revision\", drawing on cognitive and sociocognitive accounts of writing."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: m-teresa-mateo-girona-2025
    resource: "https://doi.org/10.3389/feduc.2025.1706236"
    title: "M. Teresa Mateo-Girona, Steffanie Kloss, Fernando Lillo-Fuentes. (2025). Empowering GPT as a processual writer: Didactext-guided prompting improves knowledge access, iterative revision, and overall textual quality. Front. Educ., 10, 1706236. https://doi.org/10.3389/feduc.2025.1706236"
    author: M. Teresa Mateo-Girona, Steffanie Kloss, Fernando Lillo-Fuentes
---

# Didactext model as a prompting scaffold

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 against) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
Didactext describes academic writing in "four recursive phases: knowledge access, planning, production, and revision", drawing on cognitive and sociocognitive accounts of writing. The authors turn each phase into a specific prompt, for example listing prior ideas and then making a concept map, so that GPT-4 returns intermediate artifacts instead of only a finished essay.

## Design Implications

### Context
#### Requirements
- Give a separate prompt for each phase.
- Ask for intermediate artifacts such as idea lists, concept maps, outlines and checklists.
#### Constraints
- Tested with one model and one setup of 150 mini-essay titles.
- Guided texts tended toward a more homogeneous macrostructure.

### Target Learners
- Educators and designers of AI-supported academic writing tools

### Learning Goals
- Access knowledge, plan, draft and revise academic texts

### Claims
- [Phase Guided Prompting Gives Lexically More Diverse Gpt 4 Essays](../claims/phase-guided-prompting-gives-lexically-more-diverse-gpt-4-essays.md) [+W]
- [Phase Guided Prompting Lowers Sentence Coherence In Gpt 4 Essays](../claims/phase-guided-prompting-lowers-sentence-coherence-in-gpt-4-essays.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Knowledge access** (elicits prior ideas): [Writing Prompts](../elements/writing-prompts.md). A dedicated prompt has the writer list prior ideas and build a concept map before any drafting.
2. **Planning** (structures the text): [Writing Prompts](../elements/writing-prompts.md). A separate prompt asks for an outline as an intermediate artifact before the essay is written.
3. **Production** (drafts the essay): [Writing Prompts](../elements/writing-prompts.md). A phase prompt elicits the essay text itself, built up from the earlier artifacts rather than in one shot.
4. **Revision** (checks and revises): [Writing Prompts](../elements/writing-prompts.md). A final phase prompt works through a checklist to revise the drafted academic text.

## Principles Applied
- [Process-based Writing](../principles/process-based-writing.md)

## Related Designs
- 

## Examples
-

## Key Sources
- M. Teresa Mateo-Girona, Steffanie Kloss, Fernando Lillo-Fuentes. (2025). Empowering GPT as a processual writer: Didactext-guided prompting improves knowledge access, iterative revision, and overall textual quality. Front. Educ., 10, 1706236. https://doi.org/10.3389/feduc.2025.1706236
