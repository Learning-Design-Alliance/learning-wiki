---
type: design
id: chat-dyad-agent-lamooc-collab-element
title: Chat-based dyad activities with a conversational agent and learning analytics dashboard in a MOOC
description: "A MOOC component combining weekly chat-based collaborative activities in which students \"collaborate in dyads to submit a joint answer as a team\" with a conversational agent (TIM) that injects prompts during peer disc..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-18
sources:
  - id: psathas-2023
    resource: "https://doi.org/10.1007/s11412-023-09394-0"
    title: "Psathas, G., Tegos, S., Demetriadis, S. N., & Tsiatsos, T. (2023). Exploring the impact of chat-based collaborative activities and SRL-focused interventions on students’ self-regulation profiles, participation in collaborative activities, retention, and learning in MOOCs. Intern. J. Comput.-Support. Collab. Learn 18:329–351. https://doi.org/10.1007/s11412-023-09394-0"
    author: "Psathas, G., Tegos, S., Demetriadis, S. N., & Tsiatsos, T"
---

# Chat-based dyad activities with a conversational agent and learning analytics dashboard in a MOOC

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A MOOC component combining weekly chat-based collaborative activities in which students "collaborate in dyads to submit a joint answer as a team" with a conversational agent (TIM) that injects prompts during peer discussion, plus a learning analytics module showing individual, partner, and cross-group performance graphs. Students can compare their metrics with peers and decide whether to change learning strategy; interactions with the LA module are logged.

## Design Implications

### Context
#### Requirements
- Students work in dyads with a joint reward (an activity grade); pairing is first-come-first-served and supported by scheduled timeslots and a course forum for pairing requests
#### Constraints
- Some students were unable to find a partner for chat activities, and completion required participation coefficient incentives rather than compulsory collaboration

### Target Learners
- Online MOOC learners, in this case novices learning Python and algorithmic thinking

### Learning Goals
- Productive peer dialogue, individual and group awareness, and improved learning outcomes in introductory programming

### Claims
- [Srl Interventions Increased Chat Activity Participation](../claims/srl-interventions-increased-chat-activity-participation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pair up** (form dyads): no wiki element named. Find a partner via the course forum and scheduled timeslots to work in dyads with a joint activity grade.
2. **Chat in dyads** (collaborate): [Peer Discussion](../elements/peer-discussion.md). Take part in weekly chat-based collaborative activities, working with the partner toward one answer.
3. **Agent prompts** (prompt): [Discussion Prompt](../elements/discussion-prompt.md). Receive prompts injected by the conversational agent TIM while discussing with the partner.
4. **Joint submission** (submit): [Submission](../elements/submission.md). Hand in the team's single joint answer for the activity grade.
5. **Check analytics** (compare): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). View individual, partner, and cross-group performance graphs in the learning analytics module.
6. **Adjust strategy** (decide): [Self-Assessment](../elements/self-assessment.md). Compare metrics with peers and decide whether to change learning strategy.

## Related Designs
- 

## Examples
-

## Key Sources
- Psathas, G., Tegos, S., Demetriadis, S. N., & Tsiatsos, T. (2023). Exploring the impact of chat-based collaborative activities and SRL-focused interventions on students’ self-regulation profiles, participation in collaborative activities, retention, and learning in MOOCs. Intern. J. Comput.-Support. Collab. Learn 18:329–351. https://doi.org/10.1007/s11412-023-09394-0
