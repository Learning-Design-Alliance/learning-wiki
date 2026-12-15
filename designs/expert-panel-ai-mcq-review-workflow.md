---
type: design
id: expert-panel-ai-mcq-review-workflow
title: Expert-panel human-review workflow for AI-generated MCQ drafting in a high-stakes exam
description: A structured workflow in which LLMs (ChatGPT-4o and Gemini 1.5 Pro) received the full blended-learning curriculum and generated MCQs via sequential prompting, followed by expert-panel review.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-10-12
sources:
  - id: vogt-p-2026
    resource: "https://doi.org/10.1186/s12909-026-10410-8"
    title: "Vogt P, Wolf N, Jordan S, Volz-Willems S, Jäger J, Dupont F. (2026). Can students identify AI? – A cross-sectional quantitative study about AI recognition in tablet-based MCQ assessment among fifth-year undergraduate medical students at Saarland University, Germany. BMC Medical Education. https://doi.org/10.1186/s12909-026-10410-8"
    author: Vogt P, Wolf N, Jordan S, Volz-Willems S, Jäger J, Dupont F
---

# Expert-panel human-review workflow for AI-generated MCQ drafting in a high-stakes exam

> **Design** · [All designs](index.md)
> **Evidence** · 2 claims (2 for) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 2 claims rest on one study

## Description
A structured workflow in which LLMs (ChatGPT-4o and Gemini 1.5 Pro) received the full blended-learning curriculum and generated MCQs via sequential prompting, followed by expert-panel review. The panel "accepted 82% of the questions", applied "limited expert refinement" to retained items, and excluded items needing substantial revision; 30 AI questions (18 ChatGPT, 12 Gemini) entered the exam. The authors position it so "AI-generated MCQs serve as template, while humans remain responsible for quality control".

## Design Implications

### Context
#### Requirements
- Human expert panel review of all generated items before exam use
- Provision of the full curriculum and learning materials to the LLMs for generation
#### Constraints
- 18.2% of initially generated MCQs had to be eliminated, showing the necessity of human oversight
- A visible bias underestimating FM competency was observed during human evaluation, e.g. distractors suggesting referrals for abdominal ultrasound, a common FM task

### Target Learners
- fifth-year undergraduate medical students

### Learning Goals
- Family Medicine clinical decision-making and clinical reasoning assessment

### Claims
- [Recognition Does Not Differ Ai Vs Nle](../claims/recognition-does-not-differ-ai-vs-nle.md) [+M]
- [Perceived Alignment Does Not Differ Ai Vs Nle](../claims/perceived-alignment-does-not-differ-ai-vs-nle.md) [+M]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Curriculum provision** (Ground generation): no wiki element named. The LLMs are given the full blended-learning curriculum and materials as the basis for item drafting.
2. **AI item drafting** (Generate items): [Selected-Response Assessment Items](../elements/selected-response-assessment-items.md). ChatGPT-4o and Gemini 1.5 Pro draft multiple-choice questions through sequential prompting.
3. **Expert panel review** (Quality control): [Review](../elements/review.md). A human expert panel examines every generated item before it is finalized for exam use.
4. **Refinement and exclusion** (Refine retained items): no wiki element named. The panel applies limited refinement to accepted items and discards those needing substantial revision.
5. **Exam administration** (Assess learners): [Summative Assessment](../elements/summative-assessment.md). The retained AI-drafted questions are used in the high-stakes exam for fifth-year medical students.

## Related Designs
- 

## Examples
-

## Key Sources
- Vogt P, Wolf N, Jordan S, Volz-Willems S, Jäger J, Dupont F. (2026). Can students identify AI? – A cross-sectional quantitative study about AI recognition in tablet-based MCQ assessment among fifth-year undergraduate medical students at Saarland University, Germany. BMC Medical Education. https://doi.org/10.1186/s12909-026-10410-8
