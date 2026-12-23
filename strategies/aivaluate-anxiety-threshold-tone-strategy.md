---
type: strategy
id: aivaluate-anxiety-threshold-tone-strategy
title: "Adapt AI-generated reply tone to a student anxiety threshold: gentle and supportive above 5, clear and academically focused at or below"
description: "AIvaluate's LLM-augmentation conditions the tone of suggested teacher replies on the student's self-reported anxiety level."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: yusuf-2025
    resource: "https://doi.org/10.1007/s10639-025-13755-7"
    title: "Yusuf, H., Money, A., & Daylamani-Zad, D. (2025). Towards reducing teacher burden in Performance-Based assessments using AIvaluate: an emotionally intelligent LLM-Augmented pedagogical AI conversational agent. Education and Information Technologies. https://doi.org/10.1007/s10639-025-13755-7"
    author: "Yusuf, H., Money, A., & Daylamani-Zad, D"
---

# Adapt AI-generated reply tone to a student anxiety threshold: gentle and supportive above 5, clear and academically focused at or below

> **Strategy** · [All strategies](index.md)
> **Evidence** · 2 claims (2 for) · 2 studies (2 causal), `q2` · 0 of 2 report an effect size · 2 claims rest on one study

## Description
AIvaluate's LLM-augmentation conditions the tone of suggested teacher replies on the student's self-reported anxiety level. The article specifies a conditional rule: "If the anxiety level is greater than a neutral level of 5, which indicates a higher state of anxiety, the system adjusts the response tone to be gentler and more supportive." At or below 5, the tone is set to clear and academically focused without additional emotional support. GPT-4 then generates three distinct suggested replies combining the student's message, conversation history, and emotional state. This is an implementable recipe for emotionally adaptive assessment dialogue.

## Design Implications

### Context
#### Requirements
- A live self-reported anxiety value on a 1-10 scale must be available via API before each suggestion is generated
- Suggested replies must be checked for duplication until three distinct suggestions are available
#### Constraints
- The threshold of 5 is the article's stated neutral-level cut-point on its own 1-10 anxiety scale; validity of the threshold itself is not separately tested in the supplied text

### Target Learners
- Students in oral performance-based assessments whose anxiety is self-reported in real time

### Target Learning Goals
- Maintaining productive assessment dialogue while responding to student emotional state

## Claims

- [Students reported significantly lower anxiety during AIvaluate-mediated viva sessions than during equivalent face-to-face viva assessments](../claims/aivaluate-lower-anxiety-than-face-to-face-viva.md) [+W]
- [Thematic analysis identified automated question prompts, real-time emotional insights, and remote operation as key strengths of AIvaluate](../claims/aivaluate-thematic-strengths.md) [+W]

## Related Strategies

- [Safeguard emotional data in AI-supported assessment: anonymise, restrict use to teacher support, and exclude it from grading](aivaluate-emotion-data-ethics-strategy.md)

## Examples
-

## Key Sources
- Yusuf, H., Money, A., & Daylamani-Zad, D. (2025). Towards reducing teacher burden in Performance-Based assessments using AIvaluate: an emotionally intelligent LLM-Augmented pedagogical AI conversational agent. Education and Information Technologies. https://doi.org/10.1007/s10639-025-13755-7
