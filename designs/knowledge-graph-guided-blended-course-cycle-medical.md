---
type: design
id: knowledge-graph-guided-blended-course-cycle-medical
title: "Knowledge graph-guided blended learning cycle: diagnose, target, extend"
description: Before class, students study graph units online and take pre-chapter assessments.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: li-bugang-2025
    resource: "https://doi.org/10.1186/s12909-025-08428-5"
    title: "Li Bugang, Hu Wenhui, Duan Anyan, Li Qun, Li Lin, Li Chunyun, Weng Chunyan, Peng Zekang, Chen Wei, Li Yufei. (2025). Improving medical students’ learning absorption in a knowledge graph based blended learning course. BMC Medical Education, 26, 96. https://doi.org/10.1186/s12909-025-08428-5"
    author: Li Bugang, Hu Wenhui, Duan Anyan, Li Qun, Li Lin, Li Chunyun, Weng Chunyan, Peng Zekang, Chen Wei, Li Yufei
---

# Knowledge graph-guided blended learning cycle: diagnose, target, extend

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (1 for, 1 mixed) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
Before class, students study graph units online and take pre-chapter assessments. In class, the teacher concentrates on the weak points these reveal and ends with a short quiz answered through the graph. Afterwards, "Learning resources were tailored and disseminated to individual students based on their unique profiles and learning requirements", with post-class evaluation and literature reading.

## Design Implications

### Context
#### Requirements
- A platform reporting performance on each knowledge point
- Pre-class assessments completed before the teacher plans emphasis
#### Constraints
- Tested in one course with non-randomised cohorts from different years

### Target Learners
- Undergraduate medical students

### Learning Goals
- Course knowledge in clinical diagnostics
- Absorption in learning

### Claims
- [Knowledge Graph Blended Diagnostics Course Scores Cohorts](../claims/knowledge-graph-blended-diagnostics-course-scores-cohorts.md) [+W]
- [Knowledge Graph Blended Learning Absorption Not Total Engagement](../claims/knowledge-graph-blended-learning-absorption-not-total-engagement.md) [~W]

## Patterns Used
- [Just-in-Time Teaching Feedback Loop](../patterns/just-in-time-teaching-feedback-loop.md): Pre-class online study and assessments whose results the teacher reviews to target in-class teaching at the revealed weak points, with tailored post-class resources closing the loop

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class online study** (prepare): no wiki element named. Students study graph units online before class.
2. **Pre-chapter assessment** (diagnose): [Assess performance](../elements/assess-performance.md). Students take pre-chapter assessments that reveal weak points before the teacher plans emphasis.
3. **Targeted in-class teaching** (target): [Provide guidance](../elements/provide-guidance.md). The teacher concentrates class time on the weak points the assessments reveal.
4. **In-class graph quiz** (check): [Assess performance](../elements/assess-performance.md). Class ends with a short quiz answered through the graph.
5. **Tailored post-class resources** (personalize): no wiki element named. Learning resources are tailored and disseminated to individual students based on their unique profiles and learning requirements.
6. **Post-class evaluation and reading** (extend): no wiki element named. Students complete post-class evaluation and literature reading.

## Related Designs
- [Blended Learning](../patterns/blended-learning.md)

## Examples
-

## Key Sources
- Li Bugang, Hu Wenhui, Duan Anyan, Li Qun, Li Lin, Li Chunyun, Weng Chunyan, Peng Zekang, Chen Wei, Li Yufei. (2025). Improving medical students’ learning absorption in a knowledge graph based blended learning course. BMC Medical Education, 26, 96. https://doi.org/10.1186/s12909-025-08428-5
