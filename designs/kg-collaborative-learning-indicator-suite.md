---
type: design
id: kg-collaborative-learning-indicator-suite
title: Knowledge graph-based suite of collaborative learning assessment indicators
description: "A set of six graph-based indicators the article uses to assess collaborative learning automatically from each group's knowledge graph."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-11
sources:
  - id: zheng-2023
    resource: "https://doi.org/10.1186/s41239-023-00415-4"
    title: "Zheng, L., Long, M., Chen, B., & Fan, Y. (2023). Promoting knowledge elaboration, socially shared regulation, and group performance in collaborative learning: an automated assessment and feedback approach based on knowledge graphs. International Journal of Educational Technology in Higher Education, 20, 46. https://doi.org/10.1186/s41239-023-00415-4"
    author: "Zheng, L., Long, M., Chen, B., & Fan, Y"
---

# Knowledge graph-based suite of collaborative learning assessment indicators

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 3 claims rest on one study

## Description
A set of six graph-based indicators the article uses to assess collaborative learning automatically from each group's knowledge graph. The article states that "The graph-based assessment includes a suite of analytics developed in prior studies, including the level of collaborative knowledge building, knowledge depth, knowledge convergence level, the alignment of activated knowledge range, the alignment of collaborative knowledge building level, and the closeness centrality of collaborative knowledge building." The indicators are calculated automatically and presented to learners as intragroup and intergroup assessment with personalized feedback.

## Design Implications

### Context
#### Requirements
- A predefined target knowledge graph comprising calibrated entities and relationships against which activated knowledge is compared
- Automatically constructed knowledge graphs of each group derived from online discussion transcripts
#### Constraints
- The predefined rules and thresholds of intragroup and intergroup feedback were set based on Cohen (1988), Zheng et al. (2023), and Lu et al. (2017), and are beyond the scope of this paper

### Target Learners
- college students in online collaborative learning

### Learning Goals
- characterizing group understanding of the learning topic
- assessing collaborative knowledge building, knowledge depth, and knowledge convergence

### Claims

- [Students perceived the knowledge graph-based assessment and feedback approach as improving group performance, promoting knowledge elaboration, and facilitating socially shared regulation](../claims/kg-feedback-student-perceptions.md) [+W]
- [Groups given knowledge graph-based automated assessment and feedback showed greater knowledge elaboration in their online discussions than groups without it](../claims/kg-feedback-knowledge-elaboration.md) [+W]
- [College student groups given knowledge graph-based automated assessment and feedback scored higher on posttests and group artefacts than groups without it in online collaborative learning](../claims/kg-feedback-group-performance-posttest-artefacts.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Online collaborative discussion** (collaborate): [Collaborative Discussion](../elements/collaborative-discussion.md). Groups of college students learn together online, producing the discussion transcripts the assessment draws on.
2. **Knowledge graph construction** (capture): no wiki element named. Each group's knowledge graph is automatically constructed from its online discussion transcripts.
3. **Automated indicator assessment** (assess): [Assess performance](../elements/assess-performance.md). Six graph-based indicators measure the group's collaborative knowledge building, knowledge depth, and convergence.
4. **Personalized feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Learners receive intragroup and intergroup assessment results with personalized feedback.

## Principles Applied
- [Collaborative Learning](../principles/collaborative-learning.md)

## Related Designs
- Kg Automated Assessment Feedback Tool

## Examples
-

## Key Sources
- Zheng, L., Long, M., Chen, B., & Fan, Y. (2023). Promoting knowledge elaboration, socially shared regulation, and group performance in collaborative learning: an automated assessment and feedback approach based on knowledge graphs. International Journal of Educational Technology in Higher Education, 20, 46. https://doi.org/10.1186/s41239-023-00415-4
