---
type: design
id: four-gpt-reading-comprehension-tools
title: "Four GPT-based reading-comprehension tools: AI summary, AI outline, Q&A tutor chatbot, and Socratic discussion chatbot"
description: "The study developed and tested four GPT-based AI tools for reading comprehension, described as \"an AI-generated passage summary, a Socratic method discussion chatbot, a Q&A tutor chatbot, and an AI-generated collapsib..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: etkin-hk-2025
    resource: "https://doi.org/10.3389/feduc.2025.1506752"
    title: "Etkin HK, Etkin KJ, Carter RJ and Rolle CE (2025) Differential effects of GPT-based tools on comprehension of standardized passages. Front. Educ. 10:1506752. https://doi.org/10.3389/feduc.2025.1506752"
    author: Etkin HK, Etkin KJ, Carter RJ and Rolle CE
---

# Four GPT-based reading-comprehension tools: AI summary, AI outline, Q&A tutor chatbot, and Socratic discussion chatbot

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The study developed and tested four GPT-based AI tools for reading comprehension, described as "an AI-generated passage summary, a Socratic method discussion chatbot, a Q&A tutor chatbot, and an AI-generated collapsible/expandable passage outline." The summary tool replaced the passage with an AI-generated summary; the outline tool grouped the passage into hierarchical collapsible sections; the Q&A tutor allowed open-ended questions about the passage; and the Socratic chatbot engaged users in back-and-forth dialogue alongside the full passage. Tools were delivered via a custom-built desktop web portal with GPT 4.0 prompts detailed in the Supplementary methods.

## Design Implications

### Context
#### Requirements
- An underlying GPT large language model (GPT 4.0 prompts were used)
- A desktop web portal administering standardized passages and comprehension quizzes
#### Constraints
- The article states results are subject to the specific prompts and underlying LLM used, and negative findings may be due to insufficiently robust AI tools
- Seed values were set constant to mitigate model inconsistencies, and responses were reviewed post-collection for hallucinations

### Target Learners
- college-aged participants aged 18–22 in the United States

### Learning Goals
- reading comprehension of standardized ACT reading passages

### Claims
- Ai Tools Improve Quiz Accuracy Low Performers [+M]
- [Ai Tools Worsen Quiz Accuracy High Performers](../claims/ai-tools-worsen-quiz-accuracy-high-performers.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Read the passage** (present content): [Assigned Readings](../elements/assigned-readings.md). Read the standardized ACT passage in the web portal, or the AI-generated summary that replaces it in one condition.
2. **Navigate the AI outline** (structure content): [Advance Organizers](../elements/advance-organizers.md). Work through the passage grouped into hierarchical collapsible sections.
3. **Ask the Q&A tutor** (support inquiry): [Question Formulation](../elements/question-formulation.md). Ask open-ended questions about the passage and get tutor answers.
4. **Socratic dialogue** (deepen understanding): [Structured Questioning](../elements/structured-questioning.md). Discuss the passage in back-and-forth dialogue with the Socratic chatbot alongside the full text.
5. **Take the comprehension quiz** (assess learning): [Assess performance](../elements/assess-performance.md). Complete the comprehension quiz administered after working with the passage and tool.

## Related Designs
- 

## Examples
-

## Key Sources
- Etkin HK, Etkin KJ, Carter RJ and Rolle CE (2025) Differential effects of GPT-based tools on comprehension of standardized passages. Front. Educ. 10:1506752. https://doi.org/10.3389/feduc.2025.1506752
