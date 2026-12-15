---
type: design
id: structured-prompt-three-strategies-sba
title: Structured prompts combining structural formatting, few-shot prompting, and chain-of-thought reasoning shape AI-generated MCQ quality
description: "The article's institutional workshop prompt was designed around three key strategies: \"structural formatting, few-shot prompting, and chain-of-thought reasoning.\" As illustrated in supplementary figure 2, the degree o..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-05
sources:
  - id: al-shawee-n-2026
    resource: "https://doi.org/10.5334/pme.2033"
    title: "Al-Shawee N, McElvaney G, Strawbridge J, Spooner M. (2026). When Assessment Theory Meets Generative AI: Reimagining SBA Design in Medical Education. Perspectives on Medical Education. https://doi.org/10.5334/pme.2033"
    author: Al-Shawee N, McElvaney G, Strawbridge J, Spooner M
---

# Structured prompts combining structural formatting, few-shot prompting, and chain-of-thought reasoning shape AI-generated MCQ quality

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article's institutional workshop prompt was designed around three key strategies: "structural formatting, few-shot prompting, and chain-of-thought reasoning." As illustrated in supplementary figure 2, the degree of contextual information provided to the LLM shapes the alignment of output with assessment intent and the overall quality of AI-generated MCQs — their validity, reliability, and educational impact. Well-structured prompts also reduce post-generation editing, improving cost-efficiency.

## Design Implications

### Context
#### Requirements
- Specification of parameters such as learner stage, clinical context, cognitive domain, and item structure
#### Constraints
- Even with well-structured prompts, GenAI may produce factually inaccurate, poorly calibrated, or misaligned content, so review remains essential

### Target Learners
- Medical educators writing SBA items with GenAI

### Learning Goals
- Generating curriculum-aligned, cognitively appropriate assessment items

### Claims
- Educator Hybrid Expertise Genai Item Writing [+M]
- [Institutional Responsibilities Genai Item Writing](../strategies/institutional-responsibilities-genai-item-writing.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Structure the prompt** (prepare): no wiki element named. Specify parameters such as learner stage, clinical context, cognitive domain, and item structure for the LLM.
2. **Generate MCQs** (generate): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). Produce SBA items with the LLM using structural formatting, few-shot prompting, and chain-of-thought reasoning.
3. **Review the output** (verify): no wiki element named. Check generated items for factual accuracy, calibration, and alignment with assessment intent.

## Related Designs
- 

## Examples
-

## Key Sources
- Al-Shawee N, McElvaney G, Strawbridge J, Spooner M. (2026). When Assessment Theory Meets Generative AI: Reimagining SBA Design in Medical Education. Perspectives on Medical Education. https://doi.org/10.5334/pme.2033
