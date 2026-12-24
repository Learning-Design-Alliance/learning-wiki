---
type: design
id: chatfuel-decision-tree-cell-chatbot
title: "Decision-tree chatbot 'Cell' built on the Chatfuel platform for structured quiz reminders and guided practice"
description: A rule-based educational chatbot deployed on Facebook Messenger via the no-code platform Chatfuel, used with experimental cohorts from 2019 to 2022.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: smutny-p-and-schreiberova-p-2026
    resource: "https://doi.org/10.3389/feduc.2026.1794807"
    title: "Smutny P and Schreiberova P (2026). From rules to language models: a comparative study of chatbot learning assistants. Front. Educ. 11:1794807. https://doi.org/10.3389/feduc.2026.1794807"
    author: Smutny P and Schreiberova P
---

# Decision-tree chatbot 'Cell' built on the Chatfuel platform for structured quiz reminders and guided practice

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A rule-based educational chatbot deployed on Facebook Messenger via the no-code platform Chatfuel, used with experimental cohorts from 2019 to 2022. It "presents predefined options, automates reminders, and guides learners through fixed interaction flows", including a humorous character named "Cell" with memes, persuasive notifications, a scoring gamification element, and multimedia content. Weekly it sent reminders for a voluntary ten-question quiz reviewing the prior week's topic.

## Design Implications

### Context
#### Requirements
- Deployment on the Messenger platform with a rule-based knowledge base and an intuitive conversation flow, built without advanced programming knowledge but requiring logical thinking and attention to detail
#### Constraints
- Maintaining the chatbot required updates to decision branches and testing to handle variability of student interactions; it offers limited flexibility compared with LLM systems

### Target Learners
- first-year university students in a technical STEM course

### Learning Goals
- reinforcing Excel data-processing knowledge through structured quizzes and practice

### Claims
- [Decision Tree Chatbot No Significant Achievement Gain](../claims/decision-tree-chatbot-no-significant-achievement-difference.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Weekly reminder** (nudge): no wiki element named. Receives a weekly persuasive notification prompting review of the prior week's topic.
2. **Meet Cell** (engage): no wiki element named. Chats with the humorous character Cell, who delivers memes and multimedia content.
3. **Guided flow** (guide): [Provide guidance](../elements/provide-guidance.md). Chooses among predefined options as the bot walks them through fixed interaction flows.
4. **Voluntary quiz** (practice): [Quizzes](../elements/quizzes.md). Takes the voluntary ten-question quiz reviewing the prior week's topic.
5. **Score feedback** (feedback): no wiki element named. Sees their score from the bot's scoring gamification element.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Smutny P and Schreiberova P (2026). From rules to language models: a comparative study of chatbot learning assistants. Front. Educ. 11:1794807. https://doi.org/10.3389/feduc.2026.1794807
