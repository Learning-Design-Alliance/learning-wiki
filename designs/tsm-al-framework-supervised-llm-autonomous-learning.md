---
type: design
id: tsm-al-framework-supervised-llm-autonomous-learning
title: Teacher–Student–Machine Interaction Autonomous Learning (TSM-AL) framework
description: "The TSM-AL framework assigns defined roles to three interacting agents: faculty as supervisors, facilitators and evaluators; residents as the primary reasoning agents and decision-makers; and the LLM as a \"supervised..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: wang-pengru-2026
    resource: "https://doi.org/10.1186/s12909-026-09650-5"
    title: "Wang Pengru, Li He, Tu Dingyuan, Qu Huilong, Chang Mengli, Zhang Qiying, Xu Gan, Li Bo, Wang Yingtian, Xu Wei. (2026). Teacher–student–machine interaction autonomous learning: a structured LLM-integrated framework for developing independent clinical reasoning in residency training. BMC Medical Education. https://doi.org/10.1186/s12909-026-09650-5"
    author: Wang Pengru, Li He, Tu Dingyuan, Qu Huilong, Chang Mengli, Zhang Qiying, Xu Gan, Li Bo, Wang Yingtian, Xu Wei
---

# Teacher–Student–Machine Interaction Autonomous Learning (TSM-AL) framework

> **Design** · [All designs](index.md)
> **Evidence** · 1 claim (1 for) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 1 claim rests on one study

## Description
The TSM-AL framework assigns defined roles to three interacting agents: faculty as supervisors, facilitators and evaluators; residents as the primary reasoning agents and decision-makers; and the LLM as a "supervised cognitive auxiliary rather than an authoritative diagnostic source". Instruction runs in two phases — synchronous faculty-guided in-class instruction and asynchronous self-directed learning in which residents document their reasoning for faculty review. The framework was evaluated in a randomized controlled trial in orthopedic residency training.

## Design Implications

### Context
#### Requirements
- Faculty supervision through direct observation during synchronous instruction and review of resident-documented LLM interaction logs during asynchronous learning
- Residents document their own initial problem representation and diagnostic hypotheses before consulting the LLM
#### Constraints
- Developed and evaluated in a single-center orthopedic surgery residency program; the authors state the single-center, single-specialty design limits generalizability

### Target Learners
- orthopedic surgery residents in standardized residency training

### Learning Goals
- independent diagnostic and clinical reasoning
- autonomous, self-directed learning with AI tools

### Claims
- [Tsm Al Higher Unassisted Reasoning Scores](../claims/tsm-al-higher-unassisted-reasoning-scores.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Faculty-guided class** (guided instruction): [Provide guidance](../elements/provide-guidance.md). Residents learn in synchronous in-class sessions supervised and facilitated by faculty.
2. **Initial reasoning** (independent reasoning): [Decision-Making](../elements/decision-making.md). Residents document their own initial problem representation and diagnostic hypotheses before consulting the LLM.
3. **LLM-assisted self-study** (assisted study): [Independent Study](../elements/independent-study.md). Residents pursue asynchronous self-directed learning with the LLM as a supervised cognitive auxiliary.
4. **Faculty log review** (supervised evaluation): [Assess performance](../elements/assess-performance.md). Faculty review resident-documented LLM interaction logs to supervise and evaluate asynchronous learning.

## Related Designs
- 

## Examples
-

## Key Sources
- Wang Pengru, Li He, Tu Dingyuan, Qu Huilong, Chang Mengli, Zhang Qiying, Xu Gan, Li Bo, Wang Yingtian, Xu Wei. (2026). Teacher–student–machine interaction autonomous learning: a structured LLM-integrated framework for developing independent clinical reasoning in residency training. BMC Medical Education. https://doi.org/10.1186/s12909-026-09650-5
