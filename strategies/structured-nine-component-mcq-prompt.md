---
type: strategy
id: structured-nine-component-mcq-prompt
title: Use detailed, structured prompts specifying question type, case details, distractors, explanation, source, and difficulty level
description: "Tip 6 recommends composing prompts from defined components: topic in blueprint, question type, case structure, patient details, stem, four distractors with one correct answer, explanation, information source, and diff..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-06
sources:
  - id: magzoub-mohi-eldin-2025
    resource: "https://doi.org/10.1080/10872981.2025.2532682"
    title: "Magzoub Mohi Eldin, Zafar Imran, Munshi Fadi, Shersad Fouzia. (2025). Ten tips to harnessing generative AI for high-quality MCQs in medical education assessment. Medical Education Online. https://doi.org/10.1080/10872981.2025.2532682"
    author: Magzoub Mohi Eldin, Zafar Imran, Munshi Fadi, Shersad Fouzia
---

# Use detailed, structured prompts specifying question type, case details, distractors, explanation, source, and difficulty level

> **Strategy** · [All strategies](index.md)
> **Evidence** · no claims cited

## Description
Tip 6 recommends composing prompts from defined components: topic in blueprint, question type, case structure, patient details, stem, four distractors with one correct answer, explanation, information source, and difficulty level. The authors combine components from published prompts (Zuckerman's NBME-style prompt and Kiyak's nine-component prompt) into a prototype prompt and show a ChatGPT-generated community-acquired pneumonia item that complies with the required structure.

## Design Implications

### Context
#### Requirements
- Sufficient processing time; resources fully uploaded before prompting; avoid excessive batches which may lead to biases and errors such as AI hallucinations
#### Constraints
- Generated items may need more iterations and prompt refinement to achieve the desired level of clarity and difficulty

### Target Learners
- undergraduate and graduate medical education trainees

### Target Learning Goals
- high-quality, flaw-free MCQ items matching specified format and difficulty

## Related Strategies

- [Start AI-based MCQ generation from a test blueprint specifying topic and cognitive domain](blueprint-first-ai-mcq-generation.md)
- [Subject AI-generated items to trained human expert review, including a technical review and difficulty refinement](human-expert-review-of-ai-mcqs.md)
- [Pilot AI-generated items as unscored exam items, review their psychometrics, and bank those meeting quality standards](pilot-and-bank-ai-generated-items.md)
- [Use detailed, comprehensive system prompts and patient-like prompt language to optimize LLM virtual patient performance](detailed-system-prompts-optimize-llm-virtual-patients.md)
- [Use an iteratively crafted system prompt requiring one correct answer, three plausible distractors, no giveaway clues, parallel options, and mixed cognitive levels](llm-mcq-generation-prompt-template.md)
- [Deploy AI-generated questions only for formative self-assessment with structured expert review before use](expert-review-before-ai-question-deployment.md)

## Examples
-

## Key Sources
- Magzoub Mohi Eldin, Zafar Imran, Munshi Fadi, Shersad Fouzia. (2025). Ten tips to harnessing generative AI for high-quality MCQs in medical education assessment. Medical Education Online. https://doi.org/10.1080/10872981.2025.2532682
