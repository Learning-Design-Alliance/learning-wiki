---
type: design
id: demystify-use-reflect-llm-intervention
title: "Demystify, use, and reflect: a structured LLM-intervention course design positioning LLMs as tools for supported learning"
description: "The course design centers on a structured intervention that works by \"demystifying LLMs, how they work, their capabilities, and their probabilistic nature and limitations, alongside guided use through prompting strate..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: nizamani-2026
    resource: "https://arxiv.org/abs/2610.01158"
    title: "Nizamani, S. B., Lee, Y., Donekal Chandrashekar, N., Ellis, M., & Ramakrishnan, N. (2026). Understanding Student Use of Large Language Models Across Computer Science Subfields. https://arxiv.org/abs/2610.01158"
    author: "Nizamani, S. B., Lee, Y., Donekal Chandrashekar, N., Ellis, M., & Ramakrishnan, N"
---

# Demystify, use, and reflect: a structured LLM-intervention course design positioning LLMs as tools for supported learning

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The course design centers on a structured intervention that works by "demystifying LLMs, how they work, their capabilities, and their probabilistic nature and limitations, alongside guided use through prompting strategies and iterative interaction". Rather than mandating or banning LLM use, the course leaves the decision to each student, requires students to understand, explain, and acknowledge AI-generated contributions, and adds a post-assignment reflection survey capturing prompt counts, role conceptualization, and verification strategies. This study extends the intervention by examining how its effects vary at the subfield level rather than only in aggregate.

## Design Implications

### Context
#### Requirements
- Students need access to an LLM tool (institutionally licensed Microsoft Copilot Chat was available, though not restricted to a single tool)
- Post-assignment reflection surveys must be administered immediately after task completion to capture interaction
#### Constraints
- The course did not explicitly encourage LLM use; the decision of whether and how to use them was left to each student
- Findings are tied to the specific assignments and instructional practices of a single course context

### Target Learners
- Undergraduate computer science students in a required post-CS1 problem-solving course

### Learning Goals
- Informed and responsible LLM use
- Effective prompting and iterative interaction
- Assessing the reliability of LLM-generated responses

### Claims
- [Llm Adoption Varies By Cs Assignment](../claims/llm-adoption-varies-by-cs-assignment.md) [+M]
- [Assistant Role Dominates Llm Conceptualization](../claims/assistant-role-dominates-llm-conceptualization.md) [+M]
- [Verification Nearly Universal Multiple Strategies](../claims/verification-nearly-universal-multiple-strategies.md) [+M]

## Patterns Used
- [Structured AI Prompting Cycle](../patterns/structured-ai-prompting-cycle.md): guided LLM use, where students learn prompting strategies and iteratively craft prompts, evaluate AI output reliability, and refine their prompts and products

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Demystify LLMs** (Orient): [Conceptual Overviews](../elements/conceptual-overviews.md). Teach students how LLMs work, their capabilities, and their probabilistic nature and limitations before use.
2. **Guided prompting** (Guide): [Guided Practice](../elements/guided-practice.md). Support students as they learn prompting strategies and begin using LLMs on course tasks.
3. **Iterative interaction** (Practice): [Resource Evaluation](../elements/resource-evaluation.md). Have students iteratively craft prompts, judge the reliability of AI output, and refine their prompts and products.
4. **Acknowledge contributions** (Account): no wiki element named. Require students to understand, explain, and acknowledge what the LLM contributed to their work.
5. **Post-assignment reflection** (Reflect): no wiki element named. Administer a reflection survey right after task completion capturing prompt counts, role conceptualization, and verification strategies.

## Related Designs
- 

## Examples
-

## Key Sources
- Nizamani, S. B., Lee, Y., Donekal Chandrashekar, N., Ellis, M., & Ramakrishnan, N. (2026). Understanding Student Use of Large Language Models Across Computer Science Subfields. https://arxiv.org/abs/2610.01158. [doi:10.48550/arxiv.2610.01158](https://doi.org/10.48550/arxiv.2610.01158)
