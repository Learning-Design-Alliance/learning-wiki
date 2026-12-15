---
type: design
id: maple-cr-process-oriented-scaffolding-framework
title: "MAPLE-CR process-oriented scaffolding framework: cognitive, social-interactional, and regulatory scaffolding for AI-supported PBL"
description: "The article proposes a process-oriented view of scaffolding for AI-supported PBL, defining scaffolding as \"structured support embedded in the learning workflow to help learners perform reasoning, interaction, and refl..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: zhao-zhengqi-2026
    resource: "https://doi.org/10.2196/95039"
    title: "Zhao Zhengqi, Wu Baijing, Tian Shuyuan, Hu Haigen, Hao Pengyi. (2026). Scaffolded AI-Supported Problem-Based Learning for Medical Interns: Exploratory Retrospectively Registered Randomized Controlled Evaluation With a Voluntary Feasibility Follow-Up. JMIR Medical Education. https://doi.org/10.2196/95039"
    author: Zhao Zhengqi, Wu Baijing, Tian Shuyuan, Hu Haigen, Hao Pengyi
---

# MAPLE-CR process-oriented scaffolding framework: cognitive, social-interactional, and regulatory scaffolding for AI-supported PBL

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The article proposes a process-oriented view of scaffolding for AI-supported PBL, defining scaffolding as "structured support embedded in the learning workflow to help learners perform reasoning, interaction, and reflection activities that would otherwise require sustained tutor facilitation." MAPLE-CR instantiates three complementary scaffolding forms: cognitive scaffolding (prompts for hypothesis generation, evidence justification, revision, and synthesis), social-interactional scaffolding (simulated tutor and peer roles sustaining dialogue and externalization), and regulatory scaffolding (workflow structuring, objective-coverage monitoring, phase transitions, and feedback loops). The framework treats scalability as preserving the cognitive, dialogic, and feedback-regulatory functions that make PBL educationally meaningful rather than merely automating human labor.

## Design Implications

### Context
#### Requirements
- Requires an LLM-supported multiagent environment with tutor, peer, evaluator, and advisor roles, a shared data and knowledge layer, and case-linked pretests and posttests aligned with learning objectives.
#### Constraints
- The article notes the study did not isolate specific scaffolding effects, and simulated group-process behaviors varied across sessions, so AI is unlikely to fully reproduce the nuance of human facilitation.

### Target Learners
- First-year postgraduate medical interns (resident interns)

### Learning Goals
- Clinical reasoning
- Diagnostic hypothesis generation and justification
- Collaborative discussion and reflection skills

### Claims
- [Maple Cr Formative Dimension Dissociation](../claims/maple-cr-formative-dimension-dissociation.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pretest** (baseline check): no wiki element named. Takes a case-linked pretest aligned with the learning objectives before entering the case.
2. **Case engagement** (situate problem): no wiki element named. Works through a clinical case in the AI-supported PBL environment.
3. **Hypothesis generation** (generate diagnoses): no wiki element named. Proposes diagnostic hypotheses prompted by the cognitive scaffolding.
4. **Guided dialogue** (externalize reasoning): no wiki element named. Sustains discussion with simulated tutor and peer roles that prompt externalization.
5. **Evidence justification** (defend hypotheses): [Evidence-Based Reasoning](../elements/evidence-based-reasoning.md). Justifies and weighs diagnostic hypotheses against case evidence.
6. **Revision** (refine models): [Model Revision](../elements/model-revision.md). Revises hypotheses in response to feedback loops and objective-coverage monitoring.
7. **Synthesis** (consolidate): [Knowledge Synthesis](../elements/knowledge-synthesis.md). Integrates reasoning and discussion into a cohesive understanding of the case.
8. **Posttest** (assess outcome): no wiki element named. Completes the case-linked posttest aligned with the learning objectives.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Zhao Zhengqi, Wu Baijing, Tian Shuyuan, Hu Haigen, Hao Pengyi. (2026). Scaffolded AI-Supported Problem-Based Learning for Medical Interns: Exploratory Retrospectively Registered Randomized Controlled Evaluation With a Voluntary Feasibility Follow-Up. JMIR Medical Education. https://doi.org/10.2196/95039
