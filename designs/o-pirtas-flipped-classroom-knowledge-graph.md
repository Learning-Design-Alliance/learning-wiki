---
type: design
id: o-pirtas-flipped-classroom-knowledge-graph
title: O-PIRTAS flipped classroom driven by a knowledge graph
description: "A seven-phase flipped cycle: objective, preparation, instructional video, review, testing, activity and summary."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-23
sources:
  - id: wei-hong-2025
    resource: "https://doi.org/10.1186/s12909-025-07566-0"
    title: "Wei Hong, Liu Xue, Cao Huiling, Qin Weiqi, Ma Qun and Kong Lingling. (2025). Research on the construction and application of pathology knowledge graph. BMC Medical Education, 25, 877. https://doi.org/10.1186/s12909-025-07566-0"
    author: Wei Hong, Liu Xue, Cao Huiling, Qin Weiqi, Ma Qun and Kong Lingling
---

# O-PIRTAS flipped classroom driven by a knowledge graph

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 1 claim rests on one study

## Description
A seven-phase flipped cycle: objective, preparation, instructional video, review, testing, activity and summary. The knowledge graph steers each phase, from setting goals by graph path to choosing review points; for example, the activity phase "guides group discussions with real-time teacher feedback". Students prepare with short videos and cases, and class time goes to difficult points, tests and case discussion.

## Design Implications

### Context
#### Requirements
- Objectives, cases and short videos posted before class
- Class mastery data that teachers consult when planning review and tests
#### Constraints
- Compared only with a previous cohort taught by lecture, so the contribution of each phase is unknown

### Target Learners
- Clinical medicine students taking pathology at a medical university in China

### Learning Goals
- Pathology knowledge integration
- Applying pathology to clinical cases

### Claims
- [Knowledge Graph Flipped Pathology Slightly Higher Exam Scores](../claims/knowledge-graph-flipped-pathology-slightly-higher-exam-scores.md) [+W]

## Patterns Used
- [Just-in-Time Teaching Feedback Loop](../patterns/just-in-time-teaching-feedback-loop.md): closing the flipped loop in which students' pre-class video/case preparation yields mastery data the teacher consults before class to plan review, tests and case discussion targeting the revealed difficult points

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Objective** (Set goals): no wiki element named. Sets goals by knowledge-graph path before class.
2. **Preparation** (Prepare): [Pre-Seminar Preparation](../elements/pre-seminar-preparation.md). Students prepare with short videos and cases posted before class.
3. **Instructional video** (Deliver content): no wiki element named. Short videos give first content exposure before class.
4. **Review** (Reteach gaps): no wiki element named. The teacher reviews the difficult points revealed by class mastery data.
5. **Testing** (Check mastery): [Assess performance](../elements/assess-performance.md). In-class tests check mastery, planned from the mastery data.
6. **Activity** (Apply knowledge): [Class Discussion](../elements/class-discussion.md). Guides group case discussions with real-time teacher feedback.
7. **Summary** (Consolidate): no wiki element named. Closes the seven-phase flipped cycle with a summary.

## Principles Applied
- [Flipped Learning](../principles/flipped-learning.md)

## Related Designs
- [Multimodal Pathology Knowledge Graph](multimodal-pathology-knowledge-graph.md)

## Examples
-

## Key Sources
- Wei Hong, Liu Xue, Cao Huiling, Qin Weiqi, Ma Qun and Kong Lingling. (2025). Research on the construction and application of pathology knowledge graph. BMC Medical Education, 25, 877. https://doi.org/10.1186/s12909-025-07566-0
