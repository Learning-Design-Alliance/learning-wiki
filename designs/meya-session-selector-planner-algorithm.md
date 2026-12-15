---
type: design
id: meya-session-selector-planner-algorithm
title: MEYA Session Selector/Planner algorithm recommending modules from caregiver-rated Youth Top Problems
description: "The Session Selector/Planner sits on the practitioner's homepage and \"provides module recommendations for each session for each child based on an underlying algorithm\"."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-07
sources:
  - id: wood-jeffrey-j-2024
    resource: "https://doi.org/10.1007/s10803-023-06226-w"
    title: "Wood Jeffrey J., Wood Karen S., Rosenau Kashia A., Cho An Chuen, Johnson Amanda R., Muscatello Virginia S., Tien Ingrid S., Straus Jolie, Wolpe Samara, Zeldin Ari, Kazlauskas Kristofer, McLeod Bryce D. (2024). Practitioner Adherence and Competence in MEYA, a Free Online Self-Instruction Program in Modular Psychotherapy and Counseling for Children's Autism-Related Clinical Needs. Journal of Autism and Developmental Disorders. https://doi.org/10.1007/s10803-023-06226-w"
    author: Wood Jeffrey J., Wood Karen S., Rosenau Kashia A., Cho An Chuen, Johnson Amanda R., Muscatello Virginia S., Tien Ingrid S., Straus Jolie, Wolpe Samara, Zeldin Ari, Kazlauskas Kristofer, McLeod Bryce D
---

# MEYA Session Selector/Planner algorithm recommending modules from caregiver-rated Youth Top Problems

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The Session Selector/Planner sits on the practitioner's homepage and "provides module recommendations for each session for each child based on an underlying algorithm". It uses weekly caregiver severity ratings (0-10) of up to 12 Youth Top Problems across six clinical areas, first recommending two core modules, then modules for clinical areas with a current YTP score of at least 5, in a fixed priority order, until no YTP exceeds 4 or maximum sessions are reached. Practitioners remain free to select any module regardless of the recommendation.

## Design Implications

### Context
#### Requirements
- An initial semi-structured caregiver interview (derived from the Youth Top Problems measure) eliciting up to two high-priority goals or problems per clinical area
- Weekly caregiver ratings of the child's YTPs as ongoing input data
#### Constraints
- The cutpoint of 5 (out of 10) as an indicator of clinical need was a rationally selected parameter based on clinical experience, and the article states it is an empirical question whether a different threshold would be more effective
- The article notes limitations to an intervention primarily driven by caregivers' ratings of problems and goals

### Target Learners
- Practitioners delivering once-weekly outpatient psychotherapy or counseling to autistic children and youth

### Learning Goals
- Personalized selection of intervention modules matched to each child's highest-priority clinical needs

### Claims
- 

## Patterns Used
- [Multi-Tier Prevention with Progress Monitoring](../patterns/multi-tier-prevention-with-progress-monitoring.md): running a data-driven tiering cycle in therapy: an initial caregiver interview identifies each child's priority problems, two core modules are recommended for all, weekly YTP ratings are monitored on a fixed schedule, and a fixed decision rule (score ≥5, in priority order) escalates to additional targeted modules until ratings fall below threshold

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Priority Intake** (identify priorities): no wiki element named. An initial semi-structured caregiver interview elicits up to two high-priority goals or problems per clinical area.
2. **Weekly Monitoring** (monitor progress): [Formative Assessment](../elements/formative-assessment.md). Caregivers rate the child's Youth Top Problems weekly as ongoing input to the algorithm.
3. **Core Modules** (deliver core): no wiki element named. The algorithm first recommends two core modules for every child.
4. **Targeted Escalation** (escalate support): [Adaptive Learning](../elements/adaptive-learning.md). The algorithm recommends additional modules for clinical areas with a current YTP score of at least 5, in a fixed priority order, until no YTP exceeds 4 or maximum sessions are reached.
5. **Practitioner Selection** (select modules): [Decision-Making](../elements/decision-making.md). Practitioners make the final module choice for each session, free to go against the recommendation.

## Related Designs
- Meya Online Self Instruction Platform

## Examples
-

## Key Sources
- Wood Jeffrey J., Wood Karen S., Rosenau Kashia A., Cho An Chuen, Johnson Amanda R., Muscatello Virginia S., Tien Ingrid S., Straus Jolie, Wolpe Samara, Zeldin Ari, Kazlauskas Kristofer, McLeod Bryce D. (2024). Practitioner Adherence and Competence in MEYA, a Free Online Self-Instruction Program in Modular Psychotherapy and Counseling for Children's Autism-Related Clinical Needs. Journal of Autism and Developmental Disorders. https://doi.org/10.1007/s10803-023-06226-w
