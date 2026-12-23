---
type: design
id: custom-logging-ai-programming-assistant
title: "Custom AI programming assistant with interaction logging and prompt-engineered C#-only responses"
description: A GPT-based AI programming assistant developed by the authors and integrated into Moodle.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-22
sources:
  - id: gökhan-akçapınar-2024
    resource: "https://doi.org/10.1007/s44163-024-00203-7"
    title: "Gökhan Akçapınar, Elif Sidan. (2024). AI chatbots in programming education: guiding success or encouraging plagiarism. Discover Artificial Intelligence 4:87. https://doi.org/10.1007/s44163-024-00203-7"
    author: Gökhan Akçapınar, Elif Sidan
---

# Custom AI programming assistant with interaction logging and prompt-engineered C#-only responses

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 2 claims rest on one study

## Description
A GPT-based AI programming assistant developed by the authors and integrated into Moodle. It connects students, an AI Assistant interface, an API, and an LLM endpoint powered by OpenAI's GPT-3.5 Turbo, and logs all interactions (prompt, response text, timestamps, user identifiers) in a Microsoft SQL Server database. The model is "customized to answer questions only about C# programming language to prevent distractions by any other topic", and supports Conceptual Explanations, Code Creation, Code Completion, and Code Explanation. Logging enabled the study's analysis of student–AI interactions.

## Design Implications

### Context
#### Requirements
- Students access it through a link in the Moodle learning environment without external login; students were informed interactions would be recorded and consent obtained.
#### Constraints
- The underlying GPT-3.5 Turbo model answered the type-conversion question incorrectly, showing the assistant can generate misinformation.

### Target Learners
- First-year university students in an introductory C# programming course

### Learning Goals
- Basic programming concepts: operators, conditionals, loops, arrays, type conversion, debugging

### Claims
- [Ai Assistant Raises Programming Exam Scores D 1 56](../claims/ai-assistant-raises-programming-exam-scores-d-1-56.md) [+M]
- [Students Accept Incorrect Ai Answers 92 Percent](../claims/students-accept-incorrect-ai-answers-92-percent.md) [~M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Access** (entry): no wiki element named. Students open the assistant from a link inside Moodle without any external login, having consented to recording.
2. **Ask C# questions** (guided inquiry): [Provide guidance](../elements/provide-guidance.md). Students ask questions about C# programming and receive conceptual explanations or help creating, completing, or explaining code.

## Related Designs
- 

## Examples
-

## Key Sources
- Gökhan Akçapınar, Elif Sidan. (2024). AI chatbots in programming education: guiding success or encouraging plagiarism. Discover Artificial Intelligence 4:87. https://doi.org/10.1007/s44163-024-00203-7
