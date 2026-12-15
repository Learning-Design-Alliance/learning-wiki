---
type: design
id: chatgpt-student-model-socratic-training
title: ChatGPT as a model of a student (tutee) for practising Socratic dialogue in teacher training
description: "The article proposes using ChatGPT in the role of a tutee, or model of a student, with whom teachers can engage in Socratic dialogue, offering a \"controlled, private and safe environment\" as a starting point for pre-s..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-20
sources:
  - id: bor-gregorcic-2024
    resource: "https://iopscience.iop.org/journal/0031-9120"
    title: "Bor Gregorcic, Giulia Polverini and Andreja Sarlah. (2024). ChatGPT as a tool for honing teachers' Socratic dialogue skills. https://iopscience.iop.org/journal/0031-9120"
    author: Bor Gregorcic, Giulia Polverini and Andreja Sarlah
---

# ChatGPT as a model of a student (tutee) for practising Socratic dialogue in teacher training

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes using ChatGPT in the role of a tutee, or model of a student, with whom teachers can engage in Socratic dialogue, offering a "controlled, private and safe environment" as a starting point for pre-service teachers who lack access to students. The two versions can simulate students with different characteristics: "ChatGPT-4 modelling an easily guidable student with relatively solid physics knowledge, while ChatGPT-3.5 is modelling a more stubborn, self-confident and tougher to guide student". The ability to admit mistakes and revisit responses makes current versions suitable as a model of a student prepared to learn from its own mistakes.

## Design Implications

### Context
#### Requirements
- Tasks the chatbot answers incorrectly on the first attempt, or guiding questions to probe correct answers, so there is something to dialogue about
#### Constraints
- A chatbot can, at most, simulate a simplified model of a student and is not a replacement for genuine interactions with human students
- Cases presented are limited to interactions in natural language

### Target Learners
- pre-service physics and mathematics teachers
- in-service physics teachers

### Learning Goals
- Socratic dialogue skills
- active listening
- recognising strengths and weaknesses in student reasoning

### Claims
- [Chatgpt4 Recognises Inconsistencies Leading Questions](../claims/chatgpt4-recognises-inconsistencies-leading-questions.md) [+M]
- [Pilot Teachers Guide Chatgpt35 Successfully](../claims/pilot-teachers-guide-chatgpt35-successfully.md) [+M]

## Patterns Used
- [Socratic Tutoring Dialogue](../patterns/socratic-tutoring-dialogue.md): pre-service teachers rehearse the pattern's phases—posing a problem, eliciting the tutee's reasoning, and probing its errors with guiding questions instead of corrections—with ChatGPT role-playing the student

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Take the tutee role** (set up role-play): [Role-Playing](../elements/role-playing.md). ChatGPT is cast as a model of a student so the pre-service teacher has a tutee to dialogue with.
2. **Pose a problem** (start the dialogue): [Problem Scenario](../elements/problem-scenario.md). The teacher poses a task the chatbot will get wrong, so there is something to dialogue about.
3. **Elicit the tutee's reasoning** (draw out thinking): [Eliciting Student Thinking](../elements/eliciting-student-thinking.md). The teacher gets the simulated student to voice its reasoning before challenging it.
4. **Probe errors with guiding questions** (guide correction): [Structured Questioning](../elements/structured-questioning.md). The teacher probes the tutee's mistakes with guiding questions rather than giving corrections.

## Related Designs
- 

## Examples
-

## Key Sources
- Bor Gregorcic, Giulia Polverini and Andreja Sarlah. (2024). ChatGPT as a tool for honing teachers' Socratic dialogue skills. https://iopscience.iop.org/journal/0031-9120
