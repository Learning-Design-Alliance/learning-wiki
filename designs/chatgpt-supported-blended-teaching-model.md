---
type: design
id: chatgpt-supported-blended-teaching-model
title: Faculty-supervised ChatGPT-supported blended teaching model for a surgical internship
description: A blended teaching model in which the same core 4-week colorectal surgery curriculum was delivered with GPT-4o (via the ChatGPT web interface) supporting faculty-led activities.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: liu-zhi-2026
    resource: "https://doi.org/10.1007/s00384-026-05231-6"
    title: "Liu Zhi, Wang Menghui, Xu Haolin, Hu Sanyuan. (2026). Application of generative artificial intelligence in clinical teaching of colorectal surgery: an exploratory cluster-randomized controlled study. International Journal of Colorectal Disease 41. https://doi.org/10.1007/s00384-026-05231-6"
    author: Liu Zhi, Wang Menghui, Xu Haolin, Hu Sanyuan
---

# Faculty-supervised ChatGPT-supported blended teaching model for a surgical internship

> **Design** · [All designs](index.md)
> **Evidence** · 6 claims (5 for, 1 against) · 1 study (1 causal), `q3` · 0 of 1 report an effect size · 6 claims rest on one study

## Description
A blended teaching model in which the same core 4-week colorectal surgery curriculum was delivered with GPT-4o (via the ChatGPT web interface) supporting faculty-led activities. "Faculty used GPT-4o to assist with question answering and discussion, generate simulated colorectal patient cases and patient dialogues, and prepare text-based simulated surgical cases for instructor-guided discussion." Students interacted with these materials during supervised teaching activities, and faculty reviewed generated content before use. The article defines it as a blended model rather than an isolated test of a language model.

## Design Implications

### Context
#### Requirements
- Faculty instructors who review generated content before use and check clinical statements against accepted references or guidelines
- The same core curriculum and faculty structure as conventional teaching, with GPT-4o embedded in supervised activities
#### Constraints
- Implemented with GPT-4o through ChatGPT between June and September 2025; no fixed dated backend snapshot identifier was available and verbatim prompt histories were not prospectively archived
- Findings should not be generalized automatically to other generative AI systems, large language models, or model versions

### Target Learners
- Medical interns in a colorectal surgery rotation

### Learning Goals
- Colorectal anatomy, cancer staging, operative principles, and postoperative complication knowledge
- Laparoscopic procedural and suturing skills
- Case analysis and clinical reasoning

### Claims

- [Chatgpt Blended Teaching Higher Overall Course Score](../claims/chatgpt-blended-teaching-higher-overall-course-score.md) [+M]
- [The ChatGPT-supported arm showed a larger improvement in theoretical examination score from baseline (13.60 vs 4.83 points)](../claims/chatgpt-arm-larger-theoretical-score-gain.md) [+W]
- [All seven secondary outcomes, including final theoretical and practical examination scores, favored the ChatGPT-supported arm with Holm-adjusted P values below 0.003](../claims/chatgpt-arm-favored-all-secondary-outcomes.md) [+W]
- [The largest difference between teaching arms was in the laparoscopic procedural assessment, where the ChatGPT-supported arm scored 13.43 points higher](../claims/laparoscopic-procedural-assessment-largest-difference.md) [+W]
- [Interns in the ChatGPT-supported arm reported higher self-reported mastery and teaching satisfaction than control-arm interns](../claims/chatgpt-arm-higher-mastery-and-satisfaction.md) [+W]
- [In the cluster-level sensitivity analysis of the primary outcome, the difference was not statistically significant (exact P = 0.333), indicating limited inferential resolution with two clusters per arm](../claims/cluster-level-sensitivity-analysis-not-significant.md) [-W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Faculty-led Q&A and discussion** (guided discussion): [Class Discussion](../elements/class-discussion.md). Take part in faculty-led question answering and discussion, with GPT-4o assisting the instructors.
2. **Simulated patient cases and dialogues** (practice): [Problem Scenario](../elements/problem-scenario.md). Work through GPT-4o-generated simulated colorectal patient cases and patient dialogues during supervised teaching activities.
3. **Instructor-guided surgical case discussion** (analyze): [Case-Based Learning](../elements/case-based-learning.md). Analyze text-based simulated surgical cases in instructor-guided discussion to build case analysis and clinical reasoning.

## Related Designs
- 

## Examples
-

## Key Sources
- Liu Zhi, Wang Menghui, Xu Haolin, Hu Sanyuan. (2026). Application of generative artificial intelligence in clinical teaching of colorectal surgery: an exploratory cluster-randomized controlled study. International Journal of Colorectal Disease 41. https://doi.org/10.1007/s00384-026-05231-6
