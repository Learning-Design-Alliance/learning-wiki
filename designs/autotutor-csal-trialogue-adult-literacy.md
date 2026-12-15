---
type: design
id: autotutor-csal-trialogue-adult-literacy
title: "AutoTutor for CSAL: trialogue-based intelligent tutoring system for adult reading comprehension"
description: AutoTutor for CSAL is a web-based conversation-based ITS in which two computer agents (a teacher agent and a peer agent) hold trialogue conversations with adult learners.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-28
sources:
  - id: fang-2021
    resource: "https://doi.org/10.1007/s40593-021-00266-y"
    title: "Fang, Y., Lippert, A., Cai, Z., Chen, S., Frijters, J. C., Greenberg, D., & Graesser, A. C. (2021). Patterns of Adults with Low Literacy Skills Interacting with an Intelligent Tutoring System. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-021-00266-y"
    author: "Fang, Y., Lippert, A., Cai, Z., Chen, S., Frijters, J. C., Greenberg, D., & Graesser, A. C"
---

# AutoTutor for CSAL: trialogue-based intelligent tutoring system for adult reading comprehension

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 associational), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
AutoTutor for CSAL is a web-based conversation-based ITS in which two computer agents (a teacher agent and a peer agent) hold trialogue conversations with adult learners. The three-way conversations are designed to provide instruction on reading comprehension strategies, help adults apply strategies to texts, assess performance, and guide computer use. Lessons begin with a 2–3 min video reviewing a comprehension strategy, then agents scaffold learning by asking questions, providing short feedback, explaining answers, and giving correct responses. Game-like competitions between the student and peer agent are programmed so the human student never loses.

## Design Implications

### Context
#### Requirements
- Computer agents (teacher and peer) implementing trialogue conversations
- Lessons aligned with a comprehension-strategy curriculum (PACES)
#### Constraints
- The pragmatic communication level of comprehension was not directly implemented in the system

### Target Learners
- adults with low literacy skills

### Learning Goals
- reading comprehension strategies at multiple levels of language and discourse

### Claims
- [Four Behavioral Clusters Adult Literacy Autotutor](../claims/four-behavioral-clusters-adult-literacy-autotutor.md) [+M]

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): the entire lesson sequence is software-agent tutoring: conversational teacher and peer agents scaffold adult readers' comprehension strategies by questioning, giving feedback, and explaining answers

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Strategy video** (orients): [Conceptual Overviews](../elements/conceptual-overviews.md). A short video opens the lesson by reviewing a comprehension strategy.
2. **Agent questioning** (scaffolds): [Provide guidance](../elements/provide-guidance.md). The teacher and peer agents scaffold learning by asking questions.
3. **Apply strategies** (practices): [Guided Practice](../elements/guided-practice.md). Adults apply the comprehension strategies to texts with agent support.
4. **Feedback and explanation** (corrects): [Provide Feedback](../elements/provide-feedback.md). Agents give short feedback, explain answers, and provide correct responses.
5. **Performance assessment** (assesses): [Assess performance](../elements/assess-performance.md). The trialogue assesses performance and guides computer use.
6. **Game-like competition** (motivates): no wiki element named. The student competes with the peer agent in games rigged so the student never loses.

## Related Designs
- 

## Examples
-

## Key Sources
- Fang, Y., Lippert, A., Cai, Z., Chen, S., Frijters, J. C., Greenberg, D., & Graesser, A. C. (2021). Patterns of Adults with Low Literacy Skills Interacting with an Intelligent Tutoring System. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-021-00266-y
