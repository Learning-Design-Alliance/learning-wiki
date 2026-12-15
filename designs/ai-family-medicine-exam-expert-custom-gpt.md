---
type: design
id: ai-family-medicine-exam-expert-custom-gpt
title: "AI Family Medicine Exam Expert: a customized ChatGPT-4 configured to take the ABFM Certification Examination"
description: The AI Family Medicine Exam Expert is a specialized version of ChatGPT-4 programmed to take the ABFM Certification Examination.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: goodings-anthony-james-dec-2024
    resource: "https://doi.org/10.2196/56128"
    title: "Goodings Anthony James DEC, Kajitani S, Chhor A, Albakri A, Pastrak M, Kodancha M, Ives R, Lee YB, Kajitani K. (2024). Assessment of ChatGPT-4 in Family Medicine Board Examinations Using Advanced AI Learning and Analytical Methods: Observational Study. JMIR Medical Education. https://doi.org/10.2196/56128"
    author: Goodings Anthony James DEC, Kajitani S, Chhor A, Albakri A, Pastrak M, Kodancha M, Ives R, Lee YB, Kajitani K
---

# AI Family Medicine Exam Expert: a customized ChatGPT-4 configured to take the ABFM Certification Examination

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The AI Family Medicine Exam Expert is a specialized version of ChatGPT-4 programmed to take the ABFM Certification Examination. It was instructed to adopt the persona of a final-year family medicine resident, prioritize three family medicine textbooks loaded into its configuration, fall back on web browsing of scholarly sources such as UpToDate, and finally use its own medical knowledge for educated guesses, explaining its reasoning and resources for each answer. Questions came from the AAFP Family Medicine Board Review Questions, presented one at a time as stand-alone tasks.

## Design Implications

### Context
#### Requirements
- Access to the three configured textbooks (Rakel, Baldor, Al-Gelban et al.)
- Prompt instructions specifying persona, resource hierarchy, and output format
#### Constraints
- The textbook knowledge base is static and may not capture the evolving nature of medical knowledge, per the authors' limitations section

### Target Learners
- medical students preparing for board examinations
- family medicine residents

### Learning Goals
- family medicine board examination preparation
- clinical knowledge assessment

### Claims
- 

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Adopt resident persona** (role adoption): [Role-Playing](../elements/role-playing.md). Takes on the persona of a final-year family medicine resident before answering.
2. **Consult configured textbooks** (knowledge base): no wiki element named. Prioritizes the three family medicine textbooks loaded into its configuration.
3. **Browse scholarly sources** (fallback lookup): no wiki element named. Falls back on web browsing of scholarly sources such as UpToDate.
4. **Guess from own knowledge** (educated guessing): no wiki element named. Uses its own medical knowledge for educated guesses when other resources fail.
5. **Explain reasoning** (justify): [Justification & Argumentation](../elements/justification-argumentation.md). Explains its reasoning and resources for each answer.
6. **Answer board questions** (assessment): no wiki element named. Answers AAFP board review questions presented one at a time as stand-alone tasks.

## Related Designs
- 

## Examples
-

## Key Sources
- Goodings Anthony James DEC, Kajitani S, Chhor A, Albakri A, Pastrak M, Kodancha M, Ives R, Lee YB, Kajitani K. (2024). Assessment of ChatGPT-4 in Family Medicine Board Examinations Using Advanced AI Learning and Analytical Methods: Observational Study. JMIR Medical Education. https://doi.org/10.2196/56128
