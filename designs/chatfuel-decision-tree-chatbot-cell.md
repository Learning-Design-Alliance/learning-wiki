---
type: design
id: chatfuel-decision-tree-chatbot-cell
title: "Rule-based Chatfuel decision-tree chatbot 'Cell' with weekly quiz reminders, multimedia support, and gamification (2019–2022)"
description: "A rule-based chatbot built on the no-code platform Chatfuel and deployed in Facebook Messenger, used from 2019 to 2022 \"to send weekly quiz reminders and support students in preparing for practical exercises\"."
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

# Rule-based Chatfuel decision-tree chatbot 'Cell' with weekly quiz reminders, multimedia support, and gamification (2019–2022)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A rule-based chatbot built on the no-code platform Chatfuel and deployed in Facebook Messenger, used from 2019 to 2022 "to send weekly quiz reminders and support students in preparing for practical exercises". It presented predefined options, automated reminders, guided learners through fixed interaction flows, supported text, images, and video, and included a humorous character named 'Cell', persuasive notifications, a contact channel to learning assistants, and a scoring-system gamification element.

## Design Implications

### Context
#### Requirements
- Deployment on the Messenger platform with a rule-based knowledge base and a straightforward, intuitive conversation flow
- Ongoing maintenance requiring updates to decision branches and testing to handle variability of student interactions
#### Constraints
- Conversations were navigated primarily through buttons and pre-set options, producing a predictable but rigid user experience with limited flexibility

### Target Learners
- first-year university students in a STEM data-processing course

### Learning Goals
- reviewing weekly course topics in Excel data processing
- preparation for practical exercises via quizzes and video tutorials

### Claims
- [Decision Tree Chatbot No Significant Achievement Difference](../claims/decision-tree-chatbot-no-significant-achievement-difference.md) [+M]
- Students Evaluate Chatbots Positively Recommend [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Weekly reminder** (prompt): no wiki element named. The chatbot sends a weekly reminder to prepare for the quiz and the practical exercise.
2. **Choose an option** (navigate): [Decision-Making](../elements/decision-making.md). The learner moves through the fixed conversation flow by tapping buttons and pre-set options.
3. **Review with media** (guide): [Provide guidance](../elements/provide-guidance.md). The learner reviews the weekly Excel topic using the chatbot's text, images, and video tutorials.
4. **Take the weekly quiz** (assess): [Quizzes](../elements/quizzes.md). The learner answers quiz questions reviewing the week's Excel data-processing topic.
5. **Ask an assistant** (support): no wiki element named. A learner who gets stuck contacts a learning assistant through the chatbot's contact channel.
6. **Earn points** (motivate): no wiki element named. The learner accumulates points in the scoring system that gamifies continued preparation.

## Principles Applied
- [Gamification](../principles/gamification.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Smutny P and Schreiberova P (2026). From rules to language models: a comparative study of chatbot learning assistants. Front. Educ. 11:1794807. https://doi.org/10.3389/feduc.2026.1794807
