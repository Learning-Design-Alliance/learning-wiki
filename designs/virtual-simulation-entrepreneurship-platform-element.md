---
type: design
id: virtual-simulation-entrepreneurship-platform-element
title: Browser-based virtual simulation platform for entrepreneurship training (Vue.js/Django/PostgreSQL three-tier system)
description: A browser-based three-tier teaching platform combining a simulation engine, adaptive feedback, analytics dashboards, personalization, collaboration, and reflection tools.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: tingyu-chen-jie-liu-guocai-yin-xiaoyi-xuan-2026
    resource: "https://doi.org/10.1038/s41598-026-78786-7"
    title: "Tingyu Chen · Jie Liu · Guocai Yin · Xiaoyi Xuan. (2026). Architecture of a virtual simulation teaching platform designed for college students' innovation and entrepreneurship training and its empirical study. Scientific Reports. https://doi.org/10.1038/s41598-026-78786-7"
    author: Tingyu Chen · Jie Liu · Guocai Yin · Xiaoyi Xuan
---

# Browser-based virtual simulation platform for entrepreneurship training (Vue.js/Django/PostgreSQL three-tier system)

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A browser-based three-tier teaching platform combining a simulation engine, adaptive feedback, analytics dashboards, personalization, collaboration, and reflection tools. The article specifies its "Vue.js client, Django REST application layer, PostgreSQL data-base, role-based access, TLS-encrypted traffic, and event-level audit logs on a private university cloud", with no specialized headset required. It delivered twelve scenario-based market and finance simulations across eight weeks, logging logins, active minutes, completed scenarios, adaptive-feedback views, collaboration posts, and reflection submissions.

## Design Implications

### Context
#### Requirements
- A private university cloud deployment; the pilot used one 8-vCPU/32-GB server, 0.25 FTE IT support, and 0.20 FTE instructional-design support, per the article.
#### Constraints
- The article reports the platform should not be credited with effects in isolation from active practice, feedback, reflection, realized exposure, and novelty.

### Target Learners
- College undergraduates in innovation and entrepreneurship training

### Learning Goals
- Applied entrepreneurial competence: knowledge, financial reasoning, business planning, creativity, and pitch performance

### Claims
- [Virtual Simulation Platform Composite Learning Gain](../claims/virtual-simulation-platform-composite-learning-gain.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Scenario simulation** (practice): [Simulation](../elements/simulation.md). Works through scenario-based market and finance simulations.
2. **Adaptive feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Views adaptive feedback on completed scenarios.
3. **Collaboration** (peer exchange): no wiki element named. Posts collaboration contributions with peers.
4. **Reflection** (consolidate): no wiki element named. Submits reflections on their learning.

## Related Designs
- 

## Examples
-

## Key Sources
- Tingyu Chen · Jie Liu · Guocai Yin · Xiaoyi Xuan. (2026). Architecture of a virtual simulation teaching platform designed for college students' innovation and entrepreneurship training and its empirical study. Scientific Reports. https://doi.org/10.1038/s41598-026-78786-7
