---
type: design
id: emt-dialogue-framework-virtual-facilitator
title: Expectation–misconception-tailored (EMT) dialogue framework for automated virtual-facilitator feedback
description: "The program adapts AutoTutor-style discourse-based intelligent tutoring to teacher learning: \"we used adaptive natural language tutoring with an expectation–misconception-tailored (EMT) dialogue framework\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-24
sources:
  - id: copur-gencturk-2024
    resource: "https://doi.org/10.1016/j.compedu.2023.104963"
    title: "Copur-Gencturk, Y., Li, J., Cohen, A. S., & Orrill, C. H. (2024). The impact of an interactive, personalized computer-based teacher professional development program on student performance: A randomized controlled trial. Computers & Education, 210, 104963. https://doi.org/10.1016/j.compedu.2023.104963"
    author: "Copur-Gencturk, Y., Li, J., Cohen, A. S., & Orrill, C. H"
---

# Expectation–misconception-tailored (EMT) dialogue framework for automated virtual-facilitator feedback

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
The program adapts AutoTutor-style discourse-based intelligent tutoring to teacher learning: "we used adaptive natural language tutoring with an expectation–misconception-tailored (EMT) dialogue framework". For each activity, expectations (learning goals) and anticipated misconceptions with corresponding hints and prompts are stored as scripts; the system matches teacher input to these, drives dialogue moves with prompts and hints, and gives short feedback, reviews content, or summarizes key concepts. This mechanism operationalizes personalized, real-time feedback without a human facilitator.

## Design Implications

### Context
#### Requirements
- A pre-developed set of expectations and misconceptions with corresponding hints and prompts stored as scripts for each activity
#### Constraints
- The NLP system was limited in its ability to evaluate the accuracy of teachers' responses in relation to the expectations set, so it sometimes could not recognize the correctness of answers

### Target Learners
- middle school mathematics teachers

### Learning Goals
- content knowledge of ratios and proportional relationships
- pedagogical content knowledge of proportional reasoning

### Claims
- [Ai Opd Program Improves Student Math Performance Rct](../claims/ai-opd-program-improves-student-math-performance-rct.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Teacher input in dialogue** (elicit): no wiki element named. The teacher responds verbally to the activity so their input can be matched against stored expectations and misconceptions.
2. **Tailored dialogue moves** (guide): [Provide guidance](../elements/provide-guidance.md). The virtual facilitator drives the conversation with prompts and hints tied to expectations and anticipated misconceptions.
3. **Automated feedback and wrap-up** (feedback): [Provide Feedback](../elements/provide-feedback.md). The system delivers short feedback, reviews content, or summarizes key concepts in real time without a human facilitator.

## Related Designs
- 

## Examples
-

## Key Sources
- Copur-Gencturk, Y., Li, J., Cohen, A. S., & Orrill, C. H. (2024). The impact of an interactive, personalized computer-based teacher professional development program on student performance: A randomized controlled trial. Computers & Education, 210, 104963. https://doi.org/10.1016/j.compedu.2023.104963
