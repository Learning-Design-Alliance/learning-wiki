---
type: design
id: chatgpt-sp-bell-palsy-roleplay-element
title: ChatGPT standardized-patient role-play exercise with faculty-iteratively-developed Bell palsy prompt
description: A virtual standardized-patient exercise in which a medical student inputs a faculty-developed prompt directing ChatGPT 4.0 to present as a patient with a neurological condition (Bell palsy), then interviews the chatbo...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-06
sources:
  - id: cross-joseph-2025
    resource: "https://doi.org/10.2196/63353"
    title: "Cross Joseph, Kayalackakom Tarron, Robinson Raymond E, Vaughans Andrea, Sebastian Roopa, Hood Ricardo, Lewis Courtney, Devaraju Sumanth, Honnavar Prasanna, Naik Sheetal, Joseph Jillwin, Anand Nikhilesh, Mohammed Abdalla, Johnson Asjah, Cohen Eliran, Adeniji Teniola, Nnenna Nnaji Aisling, George Julia Elizabeth. (2025). Assessing ChatGPT's Capability as a New Age Standardized Patient: Qualitative Study. JMIR Medical Education. https://doi.org/10.2196/63353"
    author: Cross Joseph, Kayalackakom Tarron, Robinson Raymond E, Vaughans Andrea, Sebastian Roopa, Hood Ricardo, Lewis Courtney, Devaraju Sumanth, Honnavar Prasanna, Naik Sheetal, Joseph Jillwin, Anand Nikhilesh, Mohammed Abdalla, Johnson Asjah, Cohen Eliran, Adeniji Teniola, Nnenna Nnaji Aisling, George Julia Elizabeth
---

# ChatGPT standardized-patient role-play exercise with faculty-iteratively-developed Bell palsy prompt

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 qualitative), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A virtual standardized-patient exercise in which a medical student inputs a faculty-developed prompt directing ChatGPT 4.0 to present as a patient with a neurological condition (Bell palsy), then interviews the chatbot verbally via a voice control extension and attempts a differential diagnosis. The prompt "underwent an iterative process" with a 6-member faculty team assessing consistency, accuracy, likelihood of misleading, output quality, and adherence to instructions. The exercise was used with 9 students and evaluated with pre/post open-ended surveys.

## Design Implications

### Context
#### Requirements
- A carefully engineered prompt, developed iteratively by faculty, directing the LLM to adhere to the patient role and illness script
- ChatGPT accounts with voice interaction capability
- Ethical orientation of students on deidentifying data, AI limitations, and bias
#### Constraints
- The study used ChatGPT version 4.0; the model provided only positive feedback until the prompt was revised
- ChatGPT declined to answer questions on sensitive topics such as sexual history
- No visual or tonal cues are available in the interaction

### Target Learners
- medical students in the basic sciences section of an MD program

### Learning Goals
- history-taking and clinical interviewing skills
- differential diagnosis reasoning
- prompt engineering competence

### Claims
- [Chatgpt Augments Not Replaces Sps](../claims/chatgpt-augments-not-replaces-sps.md) [+M]
- [Verisimilitude Limits Chatgpt Sp](../claims/verisimilitude-limits-chatgpt-sp.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Ethical orientation** (prepare): no wiki element named. Orients students on deidentifying data, AI limitations, and bias before the encounter.
2. **Prompt the patient** (set up): no wiki element named. Student inputs the faculty-developed prompt directing ChatGPT to present as a Bell palsy patient.
3. **Voice interview** (practice): [Role-Playing](../elements/role-playing.md). Student takes a history by interviewing the chatbot patient aloud through voice control.
4. **Differential diagnosis** (reason): [Problem Scenario](../elements/problem-scenario.md). Student works through the simulated case to propose a differential diagnosis.
5. **Chatbot feedback** (respond): no wiki element named. The model gives feedback on the student's performance once the prompt was revised beyond only positive comments.

## Related Designs
- 

## Examples
-

## Key Sources
- Cross Joseph, Kayalackakom Tarron, Robinson Raymond E, Vaughans Andrea, Sebastian Roopa, Hood Ricardo, Lewis Courtney, Devaraju Sumanth, Honnavar Prasanna, Naik Sheetal, Joseph Jillwin, Anand Nikhilesh, Mohammed Abdalla, Johnson Asjah, Cohen Eliran, Adeniji Teniola, Nnenna Nnaji Aisling, George Julia Elizabeth. (2025). Assessing ChatGPT's Capability as a New Age Standardized Patient: Qualitative Study. JMIR Medical Education. https://doi.org/10.2196/63353
