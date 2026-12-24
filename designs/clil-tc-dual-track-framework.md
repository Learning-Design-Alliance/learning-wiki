---
type: design
id: clil-tc-dual-track-framework
title: CLIL-TC dual-track terminology-cognition framework
description: "The CLIL-TC model is the article's proposed pedagogical framework that operationalizes Content and Language Integrated Learning for technical courses by adding a terminology layer and a cognition layer to a chatbot's..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: ziqi-liu-and-qian-wang-2026
    resource: "https://doi.org/10.3390/app16031633"
    title: "Ziqi Liu and Qian Wang. (2026). The Application of AI Chatbot System Based on CLIL Concept in the Teaching of Artificial Intelligence Courses. Appl. Sci. https://doi.org/10.3390/app16031633"
    author: Ziqi Liu and Qian Wang
---

# CLIL-TC dual-track terminology-cognition framework

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The CLIL-TC model is the article's proposed pedagogical framework that operationalizes Content and Language Integrated Learning for technical courses by adding a terminology layer and a cognition layer to a chatbot's basic design. The article states: "The system creates a dual-track “terminology layer-cognition layer” framework that includes term recognition, multi-level explanation (contextual examples and conceptual associations), task-driven dialogues, and conversation memory bank (CMB) modules." It aims to help students form a "term-context-concept" triad and addresses the problem that "conventional CLL depends on educators and is challenging to expand" by algorithmically generating CLIL pathways for large numbers of learners.

## Design Implications

### Context
#### Requirements
- a high-frequency terminology corpus selected by TF-IDF from course textbooks, subtitles, and materials
- GPT-4-driven scenario generation that binds terms to specific contexts
#### Constraints
- Stated as a response to conventional CLIL's dependence on instructors' proficiency and difficulty of tailoring in large, diverse cohorts

### Target Learners
- non-computer science undergraduates with varied language proficiency and professional backgrounds

### Learning Goals
- concurrent advancement of AI terminology proficiency and conceptual understanding in English

### Claims
- [Chatbot Clil Higher Terminology Posttest](../claims/chatbot-clil-higher-terminology-posttest.md) [+M]

## Patterns Used
- [Content and Language Integrated Learning (CLIL)](../patterns/content-and-language-integrated-learning.md): The chatbot operationalizes CLIL for AI terminology learning: it plans terminology and conceptual outcomes as one integrated dual-track design, scaffolds term input in English via contextual examples and multi-level explanations (the terminology layer), and runs task-driven dialogues for language-focused practice, replacing instructor-dependent CLIL with algorithmically generated pathways

## Related Designs
- Clil Tc Ai Chatbot System

## Examples
-

## Key Sources
- Ziqi Liu and Qian Wang. (2026). The Application of AI Chatbot System Based on CLIL Concept in the Teaching of Artificial Intelligence Courses. Appl. Sci. https://doi.org/10.3390/app16031633
