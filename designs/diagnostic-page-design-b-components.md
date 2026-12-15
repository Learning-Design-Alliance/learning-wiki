---
type: design
id: diagnostic-page-design-b-components
title: "Diagnostic page design B: seven AI-powered components giving layered analytics and explainability"
description: "Page design B is the article's more informative and explainable diagnostic interface, created by changing design A \"in the direction of making better use of AI features\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-19
sources:
  - id: byungsoo-kim-2018
    resource: "https://doi.org/10.1145/1122445.1122456"
    title: "Byungsoo Kim, Hongseok Suh, Jaewe Heo, and Youngduck Choi. (2018). AI-Driven Interface Design for Intelligent Tutoring System Improves Student Engagement. In Woodstock '18: ACM Symposium on Neural Gaze Detection, June 03–05, 2018, Woodstock, NY. https://doi.org/10.1145/1122445.1122456"
    author: Byungsoo Kim, Hongseok Suh, Jaewe Heo, and Youngduck Choi
---

# Diagnostic page design B: seven AI-powered components giving layered analytics and explainability

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
Page design B is the article's more informative and explainable diagnostic interface, created by changing design A "in the direction of making better use of AI features". The article enumerates that "The page design B consists of the following seven components: Estimated Score, Analysis of Problem-Solving Process, Skill Proficiency, Recommended Lectures, Analysis of Users Similar to You , Adaptively Offered Curriculum and Santa Labs." Components include a five-skill radar chart on a 1-to-10 scale, peer comparison curves for users at a similar level, a personalized study plan computed from similar users' progress, and pop-up explanations of the underlying AI models.

## Design Implications

### Context
#### Requirements
- Back-end AI models computing estimated scores, skill proficiency levels, similar-user trajectories, and personalized curriculum amounts
#### Constraints
- Evaluated in the TOEIC test-preparation context of the Santa service

### Target Learners
- New incoming users of the Santa mobile ITS taking the diagnostic test

### Learning Goals
- Understanding one's strengths and weaknesses and continuing to study toward a target score

### Claims
- [Page Design B Outperforms A Engagement](../claims/page-design-b-outperforms-a-engagement.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Take the diagnostic test** (diagnose): [Assess performance](../elements/assess-performance.md). Take the Santa mobile ITS diagnostic test as a new incoming user.
2. **See estimated results** (report): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). View the Estimated Score and the Analysis of Problem-Solving Process computed by the back-end AI models.
3. **Read the skill profile** (profile): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Read the five-skill radar chart to understand strengths and weaknesses.
4. **Compare with similar users** (benchmark): [Learning Analytics-Driven Feedback](../elements/learning-analytics-feedback.md). Check the Analysis of Users Similar to You via peer comparison curves for users at a similar level.
5. **Follow the personalized plan** (recommend): no wiki element named. Study the Recommended Lectures and Adaptively Offered Curriculum computed from similar users' progress.
6. **Study toward the target** (continue): no wiki element named. Keep studying with the adaptively offered curriculum toward the target score.

## Related Designs
- Santa Mobile Its Toeic

## Examples
-

## Key Sources
- Byungsoo Kim, Hongseok Suh, Jaewe Heo, and Youngduck Choi. (2018). AI-Driven Interface Design for Intelligent Tutoring System Improves Student Engagement. In Woodstock '18: ACM Symposium on Neural Gaze Detection, June 03–05, 2018, Woodstock, NY. https://doi.org/10.1145/1122445.1122456
