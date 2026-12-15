---
type: design
id: course-specific-rag-intermediary-support-layer
title: Course-specific RAG as an intermediary layer between independent study and formal academic support
description: "The article proposes that course-specific RAG systems occupy an intermediary space between independent study and formal academic support: rather than replacing educators, they offer \"private,immediate,andcourse‐specif..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-10
sources:
  - id: andy-gray-2026
    resource: "https://arxiv.org/abs/2609.21600"
    title: "Andy Gray, Jake Hobbs. (2026). Reducing Barriers to Academic Support: Evaluating a Course-Specific RAG System for Addressing Help-Seeking Disparities in Higher Education. arXiv. https://arxiv.org/abs/2609.21600"
    author: Andy Gray, Jake Hobbs
---

# Course-specific RAG as an intermediary layer between independent study and formal academic support

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
The article proposes that course-specific RAG systems occupy an intermediary space between independent study and formal academic support: rather than replacing educators, they offer "private,immediate,andcourse‐specificguidance" as a low-friction first point of support before students engage lecturers or tutors. The account holds that help-seeking barriers extend beyond availability of services to confidence, anxiety, fear of judgement, and perceptions of whether questions are appropriate, so an accessible private channel can lower the threshold for initiating help-seeking while preserving the pedagogical role of educators. This framing informed both Beacon's design objectives and the study's evaluation questions on trust, learning support, and help-seeking.

## Design Implications

### Context
#### Requirements
- Responses must be grounded in approved teaching materials and remain aligned with module learning outcomes, so guidance is educationally appropriate rather than unrestricted.
#### Constraints
- The article states course-specific AI is not a substitute for effective teaching or student support services, and the findings come from a single institution's computing modules.

### Target Learners
- higher education students reluctant to seek help through conventional channels due to anxiety, low confidence, or fear of judgement

### Learning Goals
- initiating help-seeking
- accessing academically appropriate guidance
- building confidence before engaging formal academic support

### Claims
- [Students Avoid Help Seeking Despite Need](../claims/students-avoid-help-seeking-despite-need.md) [+M]
- [Students Prefer Independent Problem Solving First](../claims/students-prefer-independent-problem-solving-first.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Independent attempt** (attempts alone): no wiki element named. The student first works through the problem on their own before turning to any support channel.
2. **Ask the course-specific RAG** (guides): [Provide guidance](../elements/provide-guidance.md). The student initiates help-seeking by asking Beacon for private, immediate guidance grounded in approved teaching materials.
3. **Engage formal academic support** (hands off): no wiki element named. With confidence built and initial guidance in hand, the student takes remaining needs to lecturers or tutors.

## Principles Applied
- [Help Seeking](../principles/help-seeking.md)
- [Technology should augment, not supplant, learning processes in student-centered environments](../principles/technology-augments-not-supplants-processes.md)

## Related Designs

- [Four educational design objectives for course-specific AI support: course-specificity, independent learning, transparency and trust, and complementing existing teaching](four-design-objectives-course-specific-ai.md)

## Examples
-

## Key Sources
- Andy Gray, Jake Hobbs. (2026). Reducing Barriers to Academic Support: Evaluating a Course-Specific RAG System for Addressing Help-Seeking Disparities in Higher Education. arXiv. https://arxiv.org/abs/2609.21600
