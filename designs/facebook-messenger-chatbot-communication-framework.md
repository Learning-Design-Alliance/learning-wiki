---
type: design
id: facebook-messenger-chatbot-communication-framework
title: Facebook Messenger chatbot communication framework integrated with Google Classroom
description: A rule-based chatbot built with Chatfuel, Integromat and Google Sheets that extends Google Classroom into Facebook Messenger.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: chaiprasurt-2022
    resource: "https://doi.org/10.18844/wjet.v14i4.6592"
    title: "Chaiprasurt, C., Amornchewin, R. & Kunpitak (2022). Using motivation to improve learning achievement with a chatbot in blended learning. World Journal on Educational Technology: Current Issues. 14(4), 1133-1151. https://doi.org/10.18844/wjet.v14i4.6592"
    author: "Chaiprasurt, C., Amornchewin, R. & Kunpitak"
---

# Facebook Messenger chatbot communication framework integrated with Google Classroom

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A rule-based chatbot built with Chatfuel, Integromat and Google Sheets that extends Google Classroom into Facebook Messenger. It answers student queries about course notifications and announcements, topic-related information and news, URL-related instruction, assignment feedback, gradebook, attendance reporting, reinforcing feedback and grading results, retrieving per-student data from Google Sheets via an API. The article states that "The chatbot is incorporated into Facebook Messenger to include course alerts and announcements, as well as material pertaining to the subject being taught, news, and forums." Students identify themselves to retrieve personal data such as scores.

## Design Implications

### Context
#### Requirements
- Students must identify themselves (id) so the bot can retrieve personal data from Google Sheets
- The bot cannot process images; if students send images, a previous set of replies is displayed
#### Constraints
- The chatbot is rule-based and cannot respond to questions outside its predefined knowledge base

### Target Learners
- undergraduate students in high student-to-teacher ratio blended courses

### Learning Goals
- accessing course information, grades and feedback
- staying informed about deadlines and course activities

### Claims
- [Chatbot Usability Rated Good](../claims/chatbot-usability-rated-good.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Query the chatbot** (ask): no wiki element named. Asks in Messenger about course notifications, announcements, and topic-related information and news.
2. **Identify with student id** (authenticate): no wiki element named. Identifies themselves by id so the bot can pull their personal records from Google Sheets.
3. **Receive feedback and grades** (report results): [Provide Feedback](../elements/provide-feedback.md). Gets per-student scores, assignment feedback, reinforcing feedback and grading results retrieved via an API.

## Related Designs
- 

## Examples
-

## Key Sources
- Chaiprasurt, C., Amornchewin, R. & Kunpitak (2022). Using motivation to improve learning achievement with a chatbot in blended learning. World Journal on Educational Technology: Current Issues. 14(4), 1133-1151. https://doi.org/10.18844/wjet.v14i4.6592
