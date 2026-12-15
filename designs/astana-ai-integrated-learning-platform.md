---
type: design
id: astana-ai-integrated-learning-platform
title: AI-integrated educational platform for a university 3D modeling course
description: "A digital learning platform developed for a university 3D modeling course, designed to \"host digital courses, interactive assignments, assessment materials, and tools for monitoring learning outcomes\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-12
sources:
  - id: yermaganbetova-m-2026
    resource: "https://doi.org/10.3389/feduc.2026.1792353"
    title: "Yermaganbetova M, Ashimbekova A, Kaibassova D, Akhitova R and Dyussembina E (2026) Evaluating the impact of an AI-integrated learning platform on student performance: a quasi-experimental study. Front. Educ. 11:1792353. https://doi.org/10.3389/feduc.2026.1792353"
    author: Yermaganbetova M, Ashimbekova A, Kaibassova D, Akhitova R and Dyussembina E
---

# AI-integrated educational platform for a university 3D modeling course

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A digital learning platform developed for a university 3D modeling course, designed to "host digital courses, interactive assignments, assessment materials, and tools for monitoring learning outcomes". It has separate teacher and student access levels, personalized dashboards with progress records and recommendations, and AI modules that use GPT-3.5/GPT-4 for randomized question generation and formative feedback and Gemini for rubric-based assessment of practical assignments and final grading.

## Design Implications

### Context
#### Requirements
- AI algorithms that automatically analyze assignment results, recommend adaptive courses based on learner profiles, and generate recommendations for further learning
- Personal data safeguarded through encryption and secure access protocols
#### Constraints
- Course instructors retained primary responsibility for verifying and approving final grades

### Target Learners
- second-year undergraduate students in a Media Technologies program

### Learning Goals
- Blender competencies in navigation, modeling, texturing, animation, and rendering
- self-paced practice and autonomous learning

### Claims
- Ai Platform Bowker Symmetry Knowledge Gains [+M]
- [Experimental Group Higher Posttest Than Control](../claims/experimental-group-higher-posttest-than-control.md) [+M]
- [85 Percent Satisfaction Ai Platform](../claims/85-percent-satisfaction-ai-platform.md) [+M]

## Patterns Used
- [Human-Gated AI Collaboration](../patterns/human-gated-ai-collaboration.md): grading practical assignments, where Gemini assesses only within the rubric's constrained role and instructors verify and approve the final grades

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Dashboard check-in** (orients): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Logs into a personalized dashboard showing progress records and recommendations.
2. **Self-paced course work** (presents content): no wiki element named. Works through the hosted digital course content for Blender competencies at their own pace.
3. **Interactive assignments** (practices): [Formative Assessment](../elements/formative-assessment.md). Answers AI-generated randomized questions and receives formative feedback.
4. **Practical assignments** (applies skills): [Performance-Based Assessment](../elements/performance-based-assessment.md). Produces Blender modeling work in practical assignments that demonstrate course competencies.
5. **Human-gated grading** (assesses): [Assess performance](../elements/assess-performance.md). Has practical assignments assessed by Gemini within the rubric while instructors verify and approve final grades.
6. **Adaptive next steps** (redirects): no wiki element named. Receives recommendations for adaptive courses based on their learner profile and assignment results.

## Related Designs
- 

## Examples
-

## Key Sources
- Yermaganbetova M, Ashimbekova A, Kaibassova D, Akhitova R and Dyussembina E (2026) Evaluating the impact of an AI-integrated learning platform on student performance: a quasi-experimental study. Front. Educ. 11:1792353. https://doi.org/10.3389/feduc.2026.1792353
