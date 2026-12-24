---
type: design
id: ai-peer-fci-experimental-framework
title: AI Peer experimental framework with a modified Force Concept Inventory pre-test
description: A website-based experimental framework in which students complete a 30-question modified FCI pre-test, explain their reasoning for wrong answers, discuss each with an AI Peer prompted to correct the misconception, the...
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: weijers-2025
    resource: "https://arxiv.org/abs/2504.00408"
    title: "Weijers, R., Wu, D., Betts, H., Jacod, T., Guan, L. Y., Sujaya, V., Dev, K., Goel, T., Delooze, W., Rabbany, R., Wu, Y., Godbout, J.-F., & Pelrine, K. (2025). From Intuition to Understanding: Using AI Peers to Overcome Physics Misconceptions. https://arxiv.org/abs/2504.00408"
    author: "Weijers, R., Wu, D., Betts, H., Jacod, T., Guan, L. Y., Sujaya, V., Dev, K., Goel, T., Delooze, W., Rabbany, R., Wu, Y., Godbout, J.-F., & Pelrine, K"
---

# AI Peer experimental framework with a modified Force Concept Inventory pre-test

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q4` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
A website-based experimental framework in which students complete a 30-question modified FCI pre-test, explain their reasoning for wrong answers, discuss each with an AI Peer prompted to correct the misconception, then take the original FCI as post-test. The misconceptions are categorized in six sub-concepts: Kinematics, Newton's First Law, Newton's Second Law, Newton's Third Law, the Superposition Principle, and Kinds of Force. The article states "The framework can be extended to other domains and other AI systems", and code is released at the project GitHub repository.

## Design Implications

### Context
#### Requirements
- A high-quality pre- and post-test pair assessing the same concepts via different questions, and a personalized prompt supplying each student's wrong answers and explanations
#### Constraints
- Post-test was singular and immediately after treatment, so durability of gains is unknown; students had prior exposure to the post-test about 2 months earlier without answers

### Target Learners
- undergraduate students in introductory courses with concept inventories

### Learning Goals
- conceptual understanding measured by concept inventories
- misconception remediation

### Claims
- [Ai Peer Dialogue Improves Fci Gains](../claims/ai-peer-dialogue-improves-fci-gains.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Modified FCI pre-test** (diagnose): [Misconception Probes](../elements/misconception-probes.md). Students complete a 30-question modified FCI pre-test that surfaces their wrong answers across six sub-concepts.
2. **Explain wrong answers** (articulate): [Justification & Argumentation](../elements/justification-argumentation.md). Students explain their reasoning for the answers they got wrong.
3. **AI Peer dialogue** (remediate): [Provide Feedback](../elements/provide-feedback.md). Students discuss each wrong answer with an AI Peer prompted to correct the misconception.
4. **Original FCI post-test** (measure): [Assess performance](../elements/assess-performance.md). Students take the original FCI as post-test to measure conceptual gains.

## Related Designs
- 

## Examples
-

## Key Sources
- Weijers, R., Wu, D., Betts, H., Jacod, T., Guan, L. Y., Sujaya, V., Dev, K., Goel, T., Delooze, W., Rabbany, R., Wu, Y., Godbout, J.-F., & Pelrine, K. (2025). From Intuition to Understanding: Using AI Peers to Overcome Physics Misconceptions. https://arxiv.org/abs/2504.00408
