---
type: design
id: deepseek-scenario-mdt-teaching-framework
title: "Composite AI-enhanced teaching framework: DeepSeek-generated dynamic scenarios plus scenario-based simulation plus MDT integration"
description: "The article develops a novel \"AI‑driven scenario simulation combined with MDT\" teaching framework with three components: (1) DeepSeek-generated dynamic clinical cases with personalised pre-class materials and real-tim..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: wei-yanfang-2026
    resource: "https://doi.org/10.1186/s12909-026-10235-5"
    title: "Wei Yanfang, Yang Juan, Su Xue, Li Zhengdeng, Lan Yun, Zheng Sheng. (2026). Exploration and practice of a DeepSeek‑enhanced, scenario‑based teaching model integrated with a multidisciplinary team approach in gastroenterology residency training. BMC Medical Education. https://doi.org/10.1186/s12909-026-10235-5"
    author: Wei Yanfang, Yang Juan, Su Xue, Li Zhengdeng, Lan Yun, Zheng Sheng
---

# Composite AI-enhanced teaching framework: DeepSeek-generated dynamic scenarios plus scenario-based simulation plus MDT integration

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 3 studies (3 causal), `q3` · 1 of 3 report an effect size · 4 claims rest on one study

## Description
The article develops a novel "AI‑driven scenario simulation combined with MDT" teaching framework with three components: (1) DeepSeek-generated dynamic clinical cases with personalised pre-class materials and real-time speech-recognition feedback; (2) scenario-based simulation teaching with role-play and debriefing; and (3) MDT integration driven by the AI-generated Group Clinical Deficiency Report, forming a closed-loop "scenario problem identification → MDT problem solution" mechanism. DeepSeek-V3 handled dynamic case generation and content delivery, DeepSeek-R1 handled reasoning-intensive tasks, and all AI-generated content underwent faculty review. The framework was tested against CBL in an RCT of first-year gastroenterology residents.

## Design Implications

### Context
#### Requirements
- Faculty review of all AI-generated content to ensure alignment with current diagnostic standards and the syllabus
- Standardised prompt templates developed collaboratively by faculty for each clinical scenario
- A dedicated teaching management team to organise, schedule, and monitor all teaching activities
#### Constraints
- The study evaluated the combined approach and did not isolate the independent effect of each component
- DeepSeek's language capabilities are optimised for Chinese medical contexts, which may limit direct applicability to non-Chinese programmes
- Institutions lacking technical infrastructure or faculty training in AI integration may face implementation challenges

### Target Learners
- First-year standardised residency training participants in gastroenterology

### Learning Goals
- Clinical reasoning and diagnostic judgment
- Practical clinical skills
- Critical thinking dispositions
- Team collaboration

### Claims

- Deepseek Scenario Mdt Higher Knowledge Skills [+M]
- [Deepseek Scenario Mdt Higher Cctdi Total](../claims/deepseek-scenario-mdt-higher-cctdi-total.md) [+M]
- [Deepseek Scenario Mdt Higher Satisfaction](../claims/deepseek-scenario-mdt-higher-satisfaction.md) [+M]
- [PBL-DeepSeek students show higher Mini-CEX clinical competence across all seven domains than traditionally taught students](../claims/deepseek-pbl-minicex-clinical-gains.md) [+W]
- [Case-based learning combined with multidisciplinary team teaching yields superior OSCE clinical skills scores, particularly in treatment planning and doctor-patient communication, but not in physical examination.](../claims/cbl-mdt-superior-osce-clinical-skills-treatment-planning-communication.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class case preparation** (prepare): no wiki element named. DeepSeek generates dynamic clinical cases with personalised pre-class materials for each resident.
2. **Real-time feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Learners receive real-time speech-recognition feedback during content delivery.
3. **Scenario simulation** (practice): [Problem Scenario](../elements/problem-scenario.md). Learners engage in scenario-based simulation teaching with role-play.
4. **Debriefing** (reflect): no wiki element named. The simulation concludes with debriefing of the role-play experience.
5. **MDT integration** (collaborate): no wiki element named. Multidisciplinary teams work from the AI-generated Group Clinical Deficiency Report.
6. **Closed-loop problem solution** (solve): no wiki element named. The team moves from scenario problem identification to MDT problem solution in a closed loop.

## Related Designs

- [AI-human collaborative closed-loop teaching model combining virtual-case practice, formative feedback, process data and mentor debriefing](ai-human-collaborative-closed-loop-teaching-model.md)
- [MDT-CDIO integrated teaching model: four-phase closed-loop clinical learning cycle with multidisciplinary role assignment](mdt-cdio-integrated-teaching-model.md)

## Examples
-

## Key Sources
- Wei Yanfang, Yang Juan, Su Xue, Li Zhengdeng, Lan Yun, Zheng Sheng. (2026). Exploration and practice of a DeepSeek‑enhanced, scenario‑based teaching model integrated with a multidisciplinary team approach in gastroenterology residency training. BMC Medical Education. https://doi.org/10.1186/s12909-026-10235-5
