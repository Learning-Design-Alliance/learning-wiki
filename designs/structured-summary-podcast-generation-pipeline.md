---
type: design
id: structured-summary-podcast-generation-pipeline
title: Structured summarization pipeline for generating podcast scripts from textbook text
description: "The system first uses GPT-4 Turbo to convert academic text into a structural and summarized skeleton, following Laban et al.'s summarization procedure, then generates podcast segments from the skeleton with GPT-4o-min..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: vishnu-menon-2025
    resource: "https://arxiv.org/abs/2508.04787"
    title: "Vishnu Menon, Andy Cherney, Elizabeth B. Cloude, Li Zhang, Tiffany D. Do. (2025). Evaluating the Impact of LLM-guided Reflection on Learning Outcomes with Interactive AI-Generated Educational Podcasts. arXiv preprint. https://arxiv.org/abs/2508.04787"
    author: Vishnu Menon, Andy Cherney, Elizabeth B. Cloude, Li Zhang, Tiffany D. Do
---

# Structured summarization pipeline for generating podcast scripts from textbook text

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The system first uses GPT-4 Turbo to convert academic text into a structural and summarized skeleton, following Laban et al.'s summarization procedure, then generates podcast segments from the skeleton with GPT-4o-mini and synthesizes speech with OpenAI's GPT-4o TTS Alloy voice. The authors report that "using Laban et al.'s structured summarization approach to generate podcasts addressed several challenges, such as material omission", because each section corresponds to a paragraph of the source and can be generated independently, ensuring content coverage and improving interpretability and debugging.

## Design Implications

### Context
#### Requirements
- A structured summary in which each section corresponds to a paragraph from the original source, so segments can be generated independently
#### Constraints
- Direct generation from source text produced outputs constrained by the model's context window, creating an artificial ceiling on content length for longer educational materials

### Target Learners
- undergraduate college students learning from textbook content

### Learning Goals
- comprehension of textbook content delivered as audio

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Structured summarization** (Condense source): [Summarization and Synthesis](../elements/summarization-and-synthesis.md). Converts the academic textbook text into a structural and summarized skeleton following Laban et al.'s procedure.
2. **Segment generation** (Draft script): no wiki element named. Generates podcast segments from the skeleton, one section per source paragraph so each can be generated independently.
3. **Speech synthesis** (Deliver audio): no wiki element named. Synthesizes the generated podcast script into spoken audio for undergraduate students learning from textbook content.

## Principles Applied
- [Text-to-Speech](../principles/text-to-speech.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Vishnu Menon, Andy Cherney, Elizabeth B. Cloude, Li Zhang, Tiffany D. Do. (2025). Evaluating the Impact of LLM-guided Reflection on Learning Outcomes with Interactive AI-Generated Educational Podcasts. arXiv preprint. https://arxiv.org/abs/2508.04787
