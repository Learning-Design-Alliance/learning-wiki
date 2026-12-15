---
type: design
id: dialogic-teaching-theory-scaffolding-framework
title: Dialogic teaching theory as scaffolding framework for AI tutors
description: "The authors formulate their scaffolding framework upon dialogic teaching theory (Alexander, 2006), in which \"the tutor encourages exchange of ideas using follow-up questions, clues, elaborations, or recaps.\" SingaKids..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-21
sources:
  - id: zhengyuan-liu-2025
    resource: "https://arxiv.org/abs/2506.02412"
    title: "Zhengyuan Liu, Geyu Lin, Hui Li Tan, Huayun Zhang, Yanfeng Lu, Xiaoxue Gao, Stella Xin Yin, He Sun, Hock Huan Goh, Lung Hsiang Wong, Nancy F. Chen. (2025). SingaKids: A Multilingual Multimodal Dialogic Tutor for Language Learning. arXiv preprint. https://arxiv.org/abs/2506.02412"
    author: Zhengyuan Liu, Geyu Lin, Hui Li Tan, Huayun Zhang, Yanfeng Lu, Xiaoxue Gao, Stella Xin Yin, He Sun, Hock Huan Goh, Lung Hsiang Wong, Nancy F. Chen
---

# Dialogic teaching theory as scaffolding framework for AI tutors

> **Design** · [All designs](index.md)
> **Evidence** · no claims cited

## Description
The authors formulate their scaffolding framework upon dialogic teaching theory (Alexander, 2006), in which "the tutor encourages exchange of ideas using follow-up questions, clues, elaborations, or recaps." SingaKids instantiates this by sampling synthetic dialogue from a stronger teacher LLM to train smaller models to provide scaffolded interactions, and by recognizing individual learner characteristics to adjust pedagogical approach dynamically.

## Design Implications

### Context
#### Requirements
- Training data imbued with scaffolding instructions and personality-aware student simulation
#### Constraints
- Applied here to early-elementary picture description tutoring

### Target Learners
- Elementary school language learners

### Learning Goals
- Language acquisition through dialogic interaction
- Vocabulary usage and sentence construction

### Claims
- 

## Patterns Used
- [AI Tutoring](../patterns/ai-tutoring.md): SingaKids runs tutoring by software: the AI tutor calibrates how much help to give through scaffolded dialogic moves (follow-up questions, clues, elaborations, recaps) and dynamically adjusts its pedagogical approach to individual learner characteristics

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Picture description** (task): no wiki element named. The elementary language learner describes a picture as the tutoring task.
2. **Scaffolded dialogue** (scaffold): [Provide guidance](../elements/provide-guidance.md). The learner exchanges ideas with the AI tutor, which scaffolds with follow-up questions, clues, elaborations, or recaps.
3. **Dynamic adjustment** (adapt): no wiki element named. The tutor recognizes the individual learner's characteristics and adjusts its pedagogical approach accordingly.

## Principles Applied
- [Scaffolding](../principles/scaffolding.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Zhengyuan Liu, Geyu Lin, Hui Li Tan, Huayun Zhang, Yanfeng Lu, Xiaoxue Gao, Stella Xin Yin, He Sun, Hock Huan Goh, Lung Hsiang Wong, Nancy F. Chen. (2025). SingaKids: A Multilingual Multimodal Dialogic Tutor for Language Learning. arXiv preprint. https://arxiv.org/abs/2506.02412
