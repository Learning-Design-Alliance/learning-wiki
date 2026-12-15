---
type: design
id: aiml-line-chatbot-contextual-english-environment
title: AIML-based LINE ChatBot contextual English learning environment with speech-to-text recognition
description: "An after-school contextual English learning environment built on the LINE messaging platform, with conversation exercises \"based on Artiﬁcial Intelligence Markup Language (AIML) to create a contextual English learning..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-10
sources:
  - id: chien-y-c-2022
    resource: "https://doi.org/10.3389/fpsyg.2022.785752"
    title: "Chien Y-C, Wu T-T, Lai C-H and Huang Y-M (2022) Investigation of the Influence of Artificial Intelligence Markup Language-Based LINE ChatBot in Contextual English Learning. Front. Psychol. 13:785752. https://doi.org/10.3389/fpsyg.2022.785752"
    author: Chien Y-C, Wu T-T, Lai C-H and Huang Y-M
---

# AIML-based LINE ChatBot contextual English learning environment with speech-to-text recognition

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
An after-school contextual English learning environment built on the LINE messaging platform, with conversation exercises "based on Artiﬁcial Intelligence Markup Language (AIML) to create a contextual English learning environment" and speech-to-text recognition identifying students' spoken input. Students joined LINE groups, independently selected sentences from the Studio Classroom teaching materials, read them aloud, and answered peers' sentences as listening exercises while remaining anonymous, with the teacher giving feedback on articulation, pronunciation, and tone.

## Design Implications

### Context
#### Requirements
- Access to the LINE messaging platform and separate LINE groups for each class
- Classroom teaching materials (Studio Classroom) as the source of conversation sentences
- A teacher giving feedback on speaking performance elements such as articulation, pronunciation, and tone
#### Constraints
- Implemented only with the LINE ChatBot; the authors state they did not consider other platforms that might have different effects on English conversations
- Tested as 4 weeks of after-school activities with high-school classes in southern Taiwan

### Target Learners
- Second-grade high-school EFL students in Taiwan

### Learning Goals
- English speaking practice
- English listening practice

### Claims
- [Line Chatbot Speaking Listening Gains](../claims/line-chatbot-speaking-listening-gains.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Join LINE group** (join): no wiki element named. Students join their class's separate LINE group on the messaging platform.
2. **Select sentence** (select): no wiki element named. Each student independently selects sentences from the Studio Classroom teaching materials.
3. **Read aloud** (speak): [Speech-to-text](../elements/speech-to-text.md). The student reads the chosen sentence aloud while speech-to-text recognition identifies the spoken input.
4. **Answer peers** (listen): no wiki element named. The student answers peers' sentences as listening exercises while remaining anonymous.
5. **Teacher feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). The teacher gives feedback on articulation, pronunciation, and tone.

## Related Designs
- Line Chatbot Competition Scoring Mechanism

## Examples
-

## Key Sources
- Chien Y-C, Wu T-T, Lai C-H and Huang Y-M (2022) Investigation of the Influence of Artificial Intelligence Markup Language-Based LINE ChatBot in Contextual English Learning. Front. Psychol. 13:785752. https://doi.org/10.3389/fpsyg.2022.785752
