---
type: design
id: course-specific-rag-ai-tutor-marketing
title: Course-specific RAG AI tutor with instructor-written content
description: A chatbot tutor built on Microsoft Copilot with ChatGPT 4o that answers from instructor-written chapter documents rather than general knowledge.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: andrew-thoeni-2026
    resource: "https://doi.org/10.1016/j.chbr.2026.101061"
    title: "Andrew Thoeni, Luke K. Fryer. (2026). AI Tutors in Higher Education: Comparing Expectations to Evidence. https://doi.org/10.1016/j.chbr.2026.101061"
    author: Andrew Thoeni, Luke K. Fryer
---

# Course-specific RAG AI tutor with instructor-written content

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 mixed) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A chatbot tutor built on Microsoft Copilot with ChatGPT 4o that answers from instructor-written chapter documents rather than general knowledge. It explains topics, discusses, and generates short quizzes with feedback. "The content was organized into one document per chapter" with concepts, glossary, objectives and lecture transcript, and system instructions set its role and functions.

## Design Implications

### Context
#### Requirements
- Expert content supplied by the course's subject-matter expert, and system instructions that guide the tutor's responses.
- Testing of the tutor's answers against the instructions and content before release.
#### Constraints
- Each session started without content from earlier sessions, and students asked for the tutor to remember them.
- In the experiment it made no significant difference to test scores, interest, self-efficacy or engagement.

### Target Learners
- Undergraduate students in an introductory marketing course

### Learning Goals
- Understanding marketing concepts and vocabulary
- Preparing for multiple-choice course tests

### Claims
- [Rag Ai Tutor No Significant Test Score Difference Marketing](../claims/rag-ai-tutor-no-significant-test-score-difference-marketing.md) [~M]
- [Rag Ai Tutor No Significant Engagement Difference](../claims/rag-ai-tutor-no-significant-engagement-difference.md) [~M]
- [Ai Tutor Novelty Insufficient For Regular Use](../claims/ai-tutor-novelty-insufficient-for-regular-use.md) [~W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Ask for explanations** (explain): [Provide guidance](../elements/provide-guidance.md). Learners ask the tutor to explain marketing topics, with answers drawn only from the instructor's chapter documents.
2. **Discuss with the tutor** (dialogue): no wiki element named. Learners converse with the tutor about the topics to deepen understanding.
3. **Take generated quizzes** (assess): [Quizzes](../elements/quizzes.md). The tutor generates short quizzes with feedback so learners can check themselves while preparing for multiple-choice course tests.

## Related Designs
- [Ai Tutoring](../patterns/ai-tutoring.md)

## Examples
-

## Key Sources
- Andrew Thoeni, Luke K. Fryer. (2026). AI Tutors in Higher Education: Comparing Expectations to Evidence. https://doi.org/10.1016/j.chbr.2026.101061
