---
type: design
id: ai-assisted-pbl-cbl-combined-teaching-model
title: AI-assisted PBL-CBL combined teaching model integrating pre-class preparation, in-class simulation, and post-class consolidation phases
description: "The article describes a teaching model that \"combines AI-assisted PBL with CBL,\" structured across three phases: pre-class preparation with AI-supported preview tasks, in-class implementation where \"teacher-verified s..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-11-04
sources:
  - id: fang-2026
    resource: "https://doi.org/10.1186/s12909-026-09489-w"
    title: "Yang, F., Wang, J., & He, L. (2026). Application of AI-assisted PBL-CBL combined teaching in the diagnosis and treatment of post-herpetic neuralgia: a randomised controlled trial. BMC Medical Education, 26(1), 1149. https://doi.org/10.1186/s12909-026-09489-w https://doi.org/10.1186/s12909-026-09489-w"
    author: "Fang, Y., Jingmei, W., & Liping, H"
---

# AI-assisted PBL-CBL combined teaching model integrating pre-class preparation, in-class simulation, and post-class consolidation phases

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 causal), `q3` · 1 of 1 report an effect size · 4 claims rest on one study

## Description
The article describes a teaching model that "combines AI-assisted PBL with CBL," structured across three phases: pre-class preparation with AI-supported preview tasks, in-class implementation where "teacher-verified simulated patients are generated based on PHN cases" and students conduct simulated diagnosis and treatment in groups with AI evaluation, and post-class summary where groups present learning outcomes reviewed by teachers. The model integrates problem-centered inquiry (PBL) with real-case linkage of theory to practice (CBL), using AI to overcome constraints of time, place, and resources in traditional teaching.

## Design Implications

### Context
#### Requirements
- Requires an AI platform with intelligent Q&A and AI agent modules capable of generating simulated patients and evaluating treatment plans
- Requires teacher guidance and correction of biases in clinical reasoning during in-class discussion
- Requires distribution of learning materials and core questions before class
#### Constraints
- The single-center RCT tested the model over four weeks solely under simulated patient conditions, lacking the complexity found in real-life environments; the short duration failed to reflect sustained effects.

### Target Learners
- Medical interns in standardized clinical teaching

### Learning Goals
- Clinical reasoning ability
- Integration of theoretical knowledge into clinical decision-making
- Clinical skills in diagnosis and treatment planning

### Claims
- [Ai Pbl Cbl Improves Theoretical Examination Scores](../claims/ai-pbl-cbl-improves-theoretical-examination-scores.md) [+M]
- [Ai Pbl Cbl Improves Clinical Skill Examination Scores](../claims/ai-pbl-cbl-improves-clinical-skill-examination-scores.md) [+M]
- [AI-assisted PBL-CBL combined teaching yields higher Mini-CEX scores than lecture-based teaching in interviewing, physical examination, clinical judgment and communication, with no statistically significant difference in humanistic qualities/professionalism or organization/efficiency](../claims/ai-pbl-cbl-improves-mini-cex-clinical-reasoning-domains.md) [+M]
- [Ai Pbl Cbl Increases Teaching Satisfaction](../claims/ai-pbl-cbl-increases-teaching-satisfaction.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Pre-class preparation** (preview): no wiki element named. Complete AI-supported preview tasks on distributed learning materials and core questions before class.
2. **In-class simulated diagnosis and treatment** (simulate): [Simulation](../elements/simulation.md). Conduct simulated diagnosis and treatment in groups using teacher-verified AI-generated simulated patients based on PHN cases.
3. **AI evaluation and teacher correction** (feedback): [Provide Feedback](../elements/provide-feedback.md). Receive AI evaluation of treatment plans and teacher correction of biases in clinical reasoning during in-class discussion.
4. **Post-class summary** (consolidate): no wiki element named. Present group learning outcomes for teacher review.

## Principles Applied
- [Problem-based Learning](../principles/problem-based-learning.md)

## Related Designs

- [HI-AI collaborative framework for the AI-enhanced flipped classroom](hi-ai-collaborative-flipped-classroom-framework.md)
- [Five-phase integrated 3D-PBL-annotation session structure for spinal surgery teaching](five-phase-3d-pbl-annotation-session-structure.md)
- [Two-phase CSP-CBL teaching session combining pre-class chatbot patient inquiry with group synthesis and reporting](csp-cbl-two-phase-teaching-session.md)

## Examples
-

## Key Sources
- Yang, F., Wang, J., & He, L. (2026). Application of AI-assisted PBL-CBL combined teaching in the diagnosis and treatment of post-herpetic neuralgia: a randomised controlled trial. BMC Medical Education, 26(1), 1149. https://doi.org/10.1186/s12909-026-09489-w https://doi.org/10.1186/s12909-026-09489-w
