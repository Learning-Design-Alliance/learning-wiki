---
type: design
id: modularized-pbl-ai-framework-biomedical
title: Modularized PBL+AI framework for biomedical engineering education
description: A four-module instructional architecture that embeds generative AI inside problem-based learning for biomedical AI courses.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: micky-c-nnamdi-2026
    resource: "https://arxiv.org/abs/2503.16558"
    title: "Micky C. Nnamdi, J. Ben Tamo, Benoit Marteau, Wenqi Shi, May D. Wang. (2026). Advancing Problem-Based Learning in Biomedical Engineering in the Era of Generative AI. arXiv. https://arxiv.org/abs/2503.16558"
    author: Micky C. Nnamdi, J. Ben Tamo, Benoit Marteau, Wenqi Shi, May D. Wang
---

# Modularized PBL+AI framework for biomedical engineering education

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 causal), `q2` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A four-module instructional architecture that embeds generative AI inside problem-based learning for biomedical AI courses. The article states that "The design positions GenAI as a knowledge summarization module that accelerates baseline learning and supports code optimization, while preserving the role of PBL in fostering innovation and synthesis." The modules are Problem Formation (authentic biomedical briefs with curated deidentified datasets), Knowledge Inquiry Supported by AI, Problem-Solving (prototyping with team-instrumented debugging), and Presentation (reports, demos, peer review). AI is framed as a scaffold and baseline assembler of existing knowledge rather than a shortcut to solutions.

## Design Implications

### Context
#### Requirements
- Biomedical problem briefs anchored in real-world clinical or research scenarios with curated, deidentified datasets
- Institutionally approved AI tools that have undergone security and privacy review
- Instructor and TA facilitation with formative feedback at milestone stages
#### Constraints
- The article notes traditional PBL constraints historically limited activities to theoretical planning or preliminary prototypes; the framework addresses this with institutional compute infrastructure (PACE, industry partners) and standardized access policies

### Target Learners
- undergraduate and graduate biomedical engineering students
- interdisciplinary teams balancing ML/AI experience, biomedical knowledge, and programming proficiency

### Learning Goals
- biomedical AI concepts and technical depth
- critical thinking and literature critique
- teamwork and scientific communication
- ethical, regulatory, and clinical awareness

### Claims
- [Genai Pbl Higher A Rates Fewer Low Grades](../claims/genai-pbl-higher-a-rates-fewer-low-grades.md) [+W]
- [Pbl Ai Sixteen Publications High Peer Evaluations](../claims/pbl-ai-sixteen-publications-high-peer-evaluations.md) [+W]

## Patterns Used
- [Evidence-Informed Inquiry Cycle (Ask–Acquire–Appraise–Apply)](../patterns/evidence-informed-inquiry-cycle.md): The design's module sequence runs the ask–acquire–appraise–apply cycle in its setting: authentic biomedical briefs anchor the problem, Problem Formation turns the brief into an answerable problem/question, Knowledge Inquiry Supported by AI gathers candidate sources and baseline knowledge, literature critique and team-instrumented debugging appraise and test that material, and Problem-Solving applies the findings to a prototype presented with peer review

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Problem Formation** (anchor): [Question Formulation](../elements/question-formulation.md). Turns authentic biomedical briefs with curated deidentified datasets into an answerable problem.
2. **Knowledge Inquiry Supported by AI** (ground): [Guided Inquiry](../elements/guided-inquiry.md). Gathers candidate sources and baseline knowledge with GenAI acting as scaffold and summarizer.
3. **Problem-Solving** (build): [Collaborative Problem-Solving](../elements/collaborative-problem-solving.md). Prototypes solutions in interdisciplinary teams with team-instrumented debugging.
4. **Presentation** (share): [Peer Review](../elements/peer-review.md). Presents reports and demos and submits them for peer review.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs

- [Five-week modular online course structure following the Architecture of Engagement framework](architecture-of-engagement-modular-mentor-course.md)

## Examples
-

## Key Sources
- Micky C. Nnamdi, J. Ben Tamo, Benoit Marteau, Wenqi Shi, May D. Wang. (2026). Advancing Problem-Based Learning in Biomedical Engineering in the Era of Generative AI. arXiv. https://arxiv.org/abs/2503.16558
