---
type: design
id: ai-enabled-personalized-teaching-model-cardiac-surgery
title: AI-enabled personalized teaching model for cardiovascular surgery trainees (intelligent question bank + staged case-based teaching + AI standardized patients)
description: An integrated teaching model in which ChatGPT-4o generated practice questions, staged case materials, and AI-SP communication scenarios, with expert review of generated items.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: yang-yuehang-2026
    resource: "https://doi.org/10.1186/s12909-026-09993-z"
    title: "Yang Yuehang, Sheng Li, Huang Liang, Guo Qiannan, Hu Yuting, Shi Jiawei. (2026). Application of an AI-enabled personalized medical education model for improving clinical thinking among cardiovascular surgery trainees. BMC Medical Education. https://doi.org/10.1186/s12909-026-09993-z"
    author: Yang Yuehang, Sheng Li, Huang Liang, Guo Qiannan, Hu Yuting, Shi Jiawei
---

# AI-enabled personalized teaching model for cardiovascular surgery trainees (intelligent question bank + staged case-based teaching + AI standardized patients)

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
An integrated teaching model in which ChatGPT-4o generated practice questions, staged case materials, and AI-SP communication scenarios, with expert review of generated items. It combined "an intelligent question bank, staged case-based teaching, and AI-SP training", delivered over one semester with weekly AI-SP history-taking sessions and instructor feedback on learning data. Items were reviewed by two cardiovascular surgery experts for accuracy, difficulty, and syllabus consistency.

## Design Implications

### Context
#### Requirements
- Standardized prompt templates developed before the intervention
- Expert review panel to evaluate AI-generated items
- Instructor training on ChatGPT-4o use and platform-use training for all participants
- Instructor supervision and feedback to correct inaccurate AI-generated responses
#### Constraints
- AI-generated responses were not to be regarded as authoritative clinical guidance
- Findings are based on ChatGPT-4o and may not generalize to other large language models

### Target Learners
- Cardiovascular surgery trainees (registered physicians and nurses in specialized training)

### Learning Goals
- Theoretical knowledge of cardiovascular surgery
- Clinical thinking and critical thinking disposition
- History-taking and doctor–patient communication skills

### Claims
- [Ai Personalized Teaching Higher Theoretical Exam Scores](../claims/ai-personalized-teaching-higher-theoretical-exam-scores.md) [+M]
- [Ai Teaching Ctdi Cv Total Score Higher](../claims/ai-teaching-ctdi-cv-total-score-higher.md) [+M]
- [Ai Sp Interview Performance Empathy Null](../claims/ai-sp-interview-performance-empathy-null.md) [+M]
- [High Satisfaction Ai Personalized Teaching](../claims/high-satisfaction-ai-personalized-teaching.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Question-bank practice** (practice): [Practice Testing](../elements/practice-testing.md). Trainees answer ChatGPT-4o-generated practice questions from the intelligent question bank to build theoretical knowledge.
2. **Staged case teaching** (apply): [Case-Based Learning](../elements/case-based-learning.md). Trainees work through staged case materials to apply cardiovascular surgery concepts.
3. **AI-SP history-taking** (role-play): [Role-Playing](../elements/role-playing.md). Trainees take histories from the AI standardized patient in weekly sessions to practice doctor-patient communication.
4. **Instructor feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Instructors monitor learning data and correct inaccurate AI-generated responses.

## Related Designs

- [Eight-week AI-generated patient scenario programme for rehabilitation education](eight-week-ai-generated-patient-scenario-programme.md)

## Examples
-

## Key Sources
- Yang Yuehang, Sheng Li, Huang Liang, Guo Qiannan, Hu Yuting, Shi Jiawei. (2026). Application of an AI-enabled personalized medical education model for improving clinical thinking among cardiovascular surgery trainees. BMC Medical Education. https://doi.org/10.1186/s12909-026-09993-z
