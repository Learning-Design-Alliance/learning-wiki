---
type: design
id: genai-course-advising-chatbot-deepseek
title: Knowledge-enhanced GenAI course-advising chatbot built on DeepSeek-V3 with a course knowledge base
description: "The study's intervention platform is a GenAI-powered chatbot for course advising with a Go 1.21.5 backend and React 18.2.0 frontend, powered by the DeepSeek-V3 large language model with a 64k-token context window, tem..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: cuilian-zhang-2026
    resource: "https://doi.org/10.3390/educsci16060824"
    title: "Cuilian Zhang, Wei Wei and Xiao Hu. (2026). Metacognitive Scaffolding in the Age of GenAI: A Behavioral Analysis of Student–Chatbot Interactions During Course Selection. Education Sciences. https://doi.org/10.3390/educsci16060824"
    author: Cuilian Zhang, Wei Wei and Xiao Hu
---

# Knowledge-enhanced GenAI course-advising chatbot built on DeepSeek-V3 with a course knowledge base

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The study's intervention platform is a GenAI-powered chatbot for course advising with a Go 1.21.5 backend and React 18.2.0 frontend, powered by the DeepSeek-V3 large language model with a 64k-token context window, temperature 0.85, maximum response length of 2048 tokens, and conversation history of up to 30 dialogue turns. It was "coupled with a course knowledge base provided by University A, covering 80 elective courses with content descriptions, instructor information, historical enrollment data, average grades, and other relevant attributes".

## Design Implications

### Context
#### Requirements
- Course-related queries answered from the provided knowledge base; student-identifiable interaction data processed within mainland China
#### Constraints
- All student–chatbot exchanges were conducted in Chinese
- The system serves course recommendation, while students make the selection decision; the study examines the recommendation-seeking interaction, not the algorithms

### Target Learners
- Undergraduate students selecting elective courses at a polytechnic university

### Learning Goals
- Personalized course recommendation through natural-language dialogue during course selection

### Claims
- 

## Related Designs
- 

## Examples
-

## Key Sources
- Cuilian Zhang, Wei Wei and Xiao Hu. (2026). Metacognitive Scaffolding in the Age of GenAI: A Behavioral Analysis of Student–Chatbot Interactions During Course Selection. Education Sciences. https://doi.org/10.3390/educsci16060824
