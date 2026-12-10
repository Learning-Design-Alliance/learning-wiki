---
type: strategy
id: multimodal-json-input-ai-qmatrix-precision
title: Supplement visual item content with structured JSON input when using AI for Q-matrix construction
description: When generative AI must interpret assessment items containing visuals or tables, the article recommends supplying content in both image and structured data formats.
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
sources:
  - id: semih-aşiret-seçil-ömür-sünbül-2026
    resource: "https://doi.org/10.1057/s41599-026-09817-x"
    title: "Semih Aşiret & Seçil Ömür Sünbül (2026). Evaluating ChatGPT-4o's Performance in Construction of Q-Matrix for a Cognitive Diagnostic Assessment. Humanities and Social Sciences Communications. https://doi.org/10.1057/s41599-026-09817-x"
    author: "Semih Aşiret & Seçil Ömür Sünbül"
---

# Supplement visual item content with structured JSON input when using AI for Q-matrix construction

> **Strategy** · [All strategies](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
When generative AI must interpret assessment items containing visuals or tables, the article recommends supplying content in both image and structured data formats. In Study 2 all items "were provided in both image and JSON formats, leading to more accurate interpretations and solutions." The discussion presents this multimodal input strategy as a way to enhance the precision of AI-generated Q-matrices for image-based items.

## Design Implications

### Context
#### Requirements
- Access to a multimodal LLM that can process item content supplied in both image and JSON formats
- Verification that the model correctly solves each item before generating q-entries
#### Constraints
- The article notes ChatGPT-4o's performance on image-based items requires improvement due to difficulties in interpreting diagrams and spatial relationships

### Target Learners
- Researchers and assessment developers using AI to construct Q-matrices

### Target Learning Goals
- Accurate attribute-item mapping for assessment items containing visual and graphical elements

## Claims

- [Including supplemental response context in modified inputs was necessary because human raters scored target responses with access to those responses](../claims/supplemental-response-context-modified-inputs.md) [+W]

## Related Strategies

- [Include supplemental response context in model inputs when human raters used it during scoring](include-supplemental-context-in-scoring-inputs.md)

## Examples
-

## Key Sources
- Semih Aşiret & Seçil Ömür Sünbül (2026). Evaluating ChatGPT-4o's Performance in Construction of Q-Matrix for a Cognitive Diagnostic Assessment. Humanities and Social Sciences Communications. https://doi.org/10.1057/s41599-026-09817-x
