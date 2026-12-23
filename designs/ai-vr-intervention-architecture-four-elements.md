---
type: design
id: ai-vr-intervention-architecture-four-elements
title: AI + VR intervention architecture combining VR micro-scenarios, briefing–execution–debriefing cycles, generative-AI formative feedback, and systematic dose/fidelity logging
description: "The article describes an integrated AI + VR instructional architecture built from four design elements: \"VR micro-scenarios aligned with course outcomes\"; \"Structured briefing–execution–debriefing cycles\" in which ins..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: roberto-gómez-tobías-2026
    resource: "https://doi.org/10.3390/data11010006"
    title: "Roberto Gómez Tobías. (2026). Dataset on AI- and VR-Supported Communication and Problem-Solving Performance in Undergraduate Courses: A Clustered Quasi-Experiment in Mexico. Data, 11(1), 6. https://doi.org/10.3390/data11010006"
    author: Roberto Gómez Tobías
---

# AI + VR intervention architecture combining VR micro-scenarios, briefing–execution–debriefing cycles, generative-AI formative feedback, and systematic dose/fidelity logging

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The article describes an integrated AI + VR instructional architecture built from four design elements: "VR micro-scenarios aligned with course outcomes"; "Structured briefing–execution–debriefing cycles" in which instructors make rubrics explicit, students enact immersive scenarios, and debriefing analyzes performance against rubric criteria; "Generative-AI formative feedback" framed as suggestions rather than complete solutions; and "Systematic logging of AI and VR "dose" and fidelity". The architecture preserves the same curricular content, learning outcomes and assessment tasks as comparison courses.

## Design Implications

### Context
#### Requirements
- Instructor training on the architecture, rubrics and fidelity checklists; a secure institutional interface for the generative AI tutor; fidelity checklists to verify briefing and structured debriefing were completed as planned
#### Constraints
- The article states immersive environments can overload working memory and distract from core learning objectives if not carefully designed and integrated, citing cognitive load and multimedia learning research

### Target Learners
- undergraduate students in case-based business courses

### Learning Goals
- oral communication
- problem-solving/decision-making

### Claims
- Ai Vr Session Dose Operationalization [+M]

## Patterns Used
- [Prebrief-Enact-Debrief Simulation Session](../patterns/prebrief-enact-debrief-simulation-session.md): structuring each VR micro-scenario session as a fixed briefing–execution–debriefing arc in which instructors make rubrics and objectives explicit before immersion, students enact the immersive case-based business scenario, and a structured debrief analyzes performance against the rubric criteria

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Prebrief** (orient): [Prebriefing](../elements/prebriefing.md). Instructors make rubrics and objectives explicit before students immerse in the VR scenario.
2. **Enact** (practice): [Scenario-Based Learning](../elements/scenario-based-learning.md). Students enact the immersive case-based business scenario as a VR micro-scenario aligned with course outcomes.
3. **Debrief** (analyze): no wiki element named. A structured debrief analyzes the student's performance against the rubric criteria.
4. **AI formative feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). The generative-AI tutor supplies formative feedback framed as suggestions rather than complete solutions.

## Related Designs
- 

## Examples
-

## Key Sources
- Roberto Gómez Tobías. (2026). Dataset on AI- and VR-Supported Communication and Problem-Solving Performance in Undergraduate Courses: A Clustered Quasi-Experiment in Mexico. Data, 11(1), 6. https://doi.org/10.3390/data11010006
