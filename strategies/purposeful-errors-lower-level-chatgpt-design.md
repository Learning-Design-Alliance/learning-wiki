---
type: strategy
id: purposeful-errors-lower-level-chatgpt-design
title: Design teachable ChatGPT sessions with purposeful errors or lower-level models so learners practice error correction
description: "For error-correction skill, the article recommends that \"incorporating scenarios where learners must identify and correct errors, such as purposeful mistakes by the AI, can be beneficial\", and that designers focus \"mo..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
sources:
  - id: angxuan-chen-2024
    resource: "https://arxiv.org/abs/2412.15226"
    title: "Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226"
    author: Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang
---

# Design teachable ChatGPT sessions with purposeful errors or lower-level models so learners practice error correction

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
For error-correction skill, the article recommends that "incorporating scenarios where learners must identify and correct errors, such as purposeful mistakes by the AI, can be beneficial", and that designers focus "more on lower-level ChatGPT, which may introduce more opportunities for students to correct errors". Pedagogical design should target the learning processes stimulated, not solely the accuracy of AI-generated content.

## Design Implications

### Context
#### Requirements
- Deliberately imperfect agent responses that learners can detect and correct during code generation
#### Constraints
- Derived from a null correctness result; the suggestion that GPT-3.5 would work better than GPT-4 is the authors' speculation, not a tested comparison

### Target Learners
- university students learning programming

### Target Learning Goals
- error-correction and debugging skill
- judging the correctness of generated code

## Related Patterns
- [Error-Embedded Simulation (Room of Horrors)](../patterns/error-embedded-simulation.md): carries out Hunt and document

## Related Strategies

- [Apply error mitigation such as self-consistency before deploying LLM-generated help, and frame unmitigated LLM feedback as an imperfect source](mitigate-llm-hint-errors-before-deployment.md)
- [Introduce prompt-engineering training before students use Gen AI for structured self-study techniques](prompt-engineering-training-before-gen-ai-self-study.md)
- [Focus computational-modeling instruction on debugging practice, including qualitative analysis, not only correcting procedural mistakes](teach-debugging-and-qualitative-habits-of-mind.md)
- [Hand out purposely broken code samples for learners to fix or improve](broken-code-sample-repair-strategy.md)

## Examples
-

## Key Sources
- Angxuan Chen, Yuang Wei, Huixiao Le, Yan Zhang. (2024). Learning-by-Teaching with ChatGPT: The Effect of Teachable ChatGPT Agent on Programming Education. arXiv. https://arxiv.org/abs/2412.15226
