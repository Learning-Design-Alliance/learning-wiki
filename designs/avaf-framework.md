---
type: design
id: avaf-framework
title: Assignment-to-Viva Assessment Framework (AVAF)
description: "AVAF is a conceptual framework that reframes generative AI from a threat to integrity into a means of supporting oral checks of students' understanding of their own written work."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: md-mainul-islam-2026
    resource: "https://doi.org/10.3390/educsci16122007"
    title: "Md Mainul Islam, Sraboni Datta and Sutirtha Chowdhury. (2026). Generating Personalized Viva Questions from Students' Own Assignments with Artificial Intelligence and Bloom's Revised Taxonomy: A Design-Science Study in Higher Education. Educ. Sci. 16(12), 2007. https://doi.org/10.3390/educsci16122007"
    author: Md Mainul Islam, Sraboni Datta and Sutirtha Chowdhury
---

# Assignment-to-Viva Assessment Framework (AVAF)

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
AVAF is a conceptual framework that reframes generative AI from a threat to integrity into a means of supporting oral checks of students' understanding of their own written work. It "combines authentic assessment principles, Bloom's Revised Taxonomy ... and a human-in-the-loop design to convert a single student submission into a ten-question viva, sequenced by intended cognitive level, for lecturer review." It is structured as five loosely coupled layers (Document Ingestion, Semantic Analysis, Pedagogical Reasoning, Question Generation, Human Validation and Delivery), with concepts extracted and cognitively classified before a structured prompt is built, so the raw assignment is never passed to the language model unmediated.

## Design Implications

### Context
#### Requirements
- The lecturer must review, edit, approve or reject every generated question before it reaches a student; review and approval are exercised by the lecturer outside the software in the current build.
#### Constraints
- Document extraction yields plain text, so headings and table layout are flattened; Easy/Medium/Hard labels describe intended cognitive demand, not empirically calibrated difficulty; probing understanding of one's own work does not, on its own, establish authorship.

### Target Learners
- third-year undergraduate materials-engineering students

### Learning Goals
- explain, justify and defend the methods, calculations and conclusions of one's own submitted work

### Claims
- Lecturer Review Every Question [+M]

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): the AI's role is constrained in advance (mediated, cognitively classified question generation rather than raw submission passthrough), the viva is generated only from the student's own already-produced work, and the lecturer critiques and approves or rejects every AI-generated question before it reaches a student

## Related Designs
- 

## Examples
-

## Key Sources
- Md Mainul Islam, Sraboni Datta and Sutirtha Chowdhury. (2026). Generating Personalized Viva Questions from Students' Own Assignments with Artificial Intelligence and Bloom's Revised Taxonomy: A Design-Science Study in Higher Education. Educ. Sci. 16(12), 2007. https://doi.org/10.3390/educsci16122007
