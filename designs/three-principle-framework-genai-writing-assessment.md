---
type: design
id: three-principle-framework-genai-writing-assessment
title: "Three-principle framework for ethical GenAI integration in writing assessment: transparency, human mediation, reflective practice"
description: "The paper proposes \"a three-principle framework (transparency, human mediation, reflective practice) for ethical GenAI integration in writing assessment.\" Transparency functions not merely as disclosure but as a pedag..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-11
sources:
  - id: rayed-alghamdi-2026
    resource: "https://orcid.org/0000-0002-6277-2124"
    title: "Rayed AlGhamdi. (2026). Who Should Grade My Work? Student Perspectives on Transparent AI-Assisted Writing Assessment in Higher Education. https://orcid.org/0000-0002-6277-2124"
    author: Rayed AlGhamdi
---

# Three-principle framework for ethical GenAI integration in writing assessment: transparency, human mediation, reflective practice

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The paper proposes "a three-principle framework (transparency, human mediation, reflective practice) for ethical GenAI integration in writing assessment." Transparency functions not merely as disclosure but as a pedagogical strategy that surfaces learners' assumptions, concerns, and values regarding GenAI. Human mediation reflects participants' positioning of the instructor as the appropriate authority over grading decisions and a safeguard against AI error. Reflective practice reflects the post-assessment reflective design in which students examined the evaluation itself.

## Design Implications

### Context
#### Requirements
- GenAI evaluation must be aligned with a rubric-based prompt tied to task objectives; students must be explicitly informed that an AI generated the feedback and score
#### Constraints
- Proposed within the bounded context and sample of this study; the authors acknowledge other tools may offer enhanced data-protection guarantees and institutional policies on AI tool selection are evolving rapidly

### Target Learners
- undergraduate students in higher education writing courses

### Learning Goals
- critical engagement with AI-mediated feedback and assessment

### Claims

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): running GenAI-generated feedback and scores within a rubric-constrained role while the instructor mediates every AI judgment and makes the final grading decision

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **GenAI evaluation** (evaluates): [Provide Feedback](../elements/provide-feedback.md). Generates feedback and a score for the student's writing under a rubric-based prompt tied to task objectives.
2. **Transparency disclosure** (discloses): no wiki element named. Explicitly tells students that an AI generated the feedback and score, surfacing their assumptions and values about GenAI.
3. **Instructor mediation** (mediates): [Assess performance](../elements/assess-performance.md). Has the instructor mediate every AI judgment and make the final grading decision as a safeguard against AI error.
4. **Post-assessment reflection** (reflects): [Review](../elements/review.md). Has students examine the evaluation itself after the assessment, critically engaging with the AI-mediated feedback.

## Principles Applied
- [Reflection](../principles/reflection.md)

## Related Designs

- [Aligned Generative AI Course Policy framework for deciding allowed and unallowed GenAI use per task](aligned-generative-ai-course-policy-framework.md)

## Examples
-

## Key Sources
- Rayed AlGhamdi. (2026). Who Should Grade My Work? Student Perspectives on Transparent AI-Assisted Writing Assessment in Higher Education. https://orcid.org/0000-0002-6277-2124
