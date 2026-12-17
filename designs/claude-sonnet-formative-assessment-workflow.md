---
type: design
id: claude-sonnet-formative-assessment-workflow
title: Claude 3.5 Sonnet–based AI-assisted formative assessment generation workflow
description: A three-step workflow (Figure 1) combining lecture segmentation, A-SMART–aligned prompts, and expert review.
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: kiyan-tsunami-carlos-2026
    resource: "https://doi.org/10.2196/86309"
    title: "Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo. (2026). Feasibility and Acceptability of AI-Generated Formative Assessments for Patient Immunomonitoring Training: Mixed Methods Implementation Study. JMIR Formative Research. https://doi.org/10.2196/86309"
    author: Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo
---

# Claude 3.5 Sonnet–based AI-assisted formative assessment generation workflow

> **Design** · [All designs](index.md)
> **Evidence** · 4 claims (4 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 4 claims rest on one study

## Description
A three-step workflow (Figure 1) combining lecture segmentation, A-SMART–aligned prompts, and expert review. "In the second step (part 2 of the prompt), Claude 3.5 Sonnet generated 2 assessment questions per regenerated LO, ensuring that all questions were grounded in what was actually taught." Questions used 4–5 options with single or multiple correct answers, systematically varied correct-answer positions, and included individualized feedback for every option explaining correct and incorrect responses. Transcripts came from YouTube's automated captioning, used without manual correction.

## Design Implications

### Context
#### Requirements
- Video-recorded lectures with automated transcripts
- A custom educational-design prompt library to standardize output
- SME validation of accuracy, alignment, and item-writing standards before deployment
#### Constraints
- Used exclusively for anonymous formative self-assessment, never for grading or summative evaluation
- Output quality depends on prompt specificity and may vary across content domains or model versions

### Target Learners
- clinical immunologists in an online preparatory short course

### Learning Goals
- self-directed formative assessment of advanced immunological topics such as cytokine profiling and flow cytometry

### Claims

- [Ai Generated Questions 86 Percent Expert Acceptance](../claims/ai-generated-questions-86-percent-expert-acceptance.md) [+M]
- [Positive Student Perceptions Ai Formative Questions](../claims/positive-student-perceptions-ai-formative-questions.md) [+M]
- [AI-assisted question generation with expert review saved 84.4% of development time relative to lecturers' retrospective manual estimates](../claims/ai-assessment-generation-84-percent-time-savings.md) [+W]
- [In a two-model pilot, subject-matter experts judged Claude 3.5 Sonnet's question formulation superior to GPT-4o's](../claims/claude-preferred-over-gpt4o-pilot.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Watch lecture videos** (present content): no wiki element named. Learners study video-recorded lectures with automated transcripts in the online preparatory short course.
2. **Formative self-assessment** (assess): [Quizzes](../elements/quizzes.md). Learners complete anonymous formative self-assessment with two Claude-generated multiple-choice questions per learning objective.
3. **Option-level feedback** (feedback): [Provide Feedback](../elements/provide-feedback.md). Learners receive individualized feedback for every answer option explaining correct and incorrect responses.

## Principles Applied
- [Formative Assessment](../principles/formative-assessment.md)

## Related Designs
- 

## Examples
-

## Key Sources
- Kiyan Tsunami Carlos, Diro Ermias, Odin Goovaerts, Aquiles Rodrigo Henríquez-Trujillo, Karen Ferreira-Meyers, Bart K M Jacobs, Ziyanda Mwanda, Jyotsna Rimal, Jamine Pozu-Franco, Héctor Javier Montalvo Navarrete, Deogratias Katsuva Sibongwere, Jean Michel Kolie, Gradi Luakanda-Ndelemo, Tchenagnon Claude Semevo, Sotheara Heng, Diljith Kannan, Harish Hn, Luis Fucay Guin, Maria Zolfo. (2026). Feasibility and Acceptability of AI-Generated Formative Assessments for Patient Immunomonitoring Training: Mixed Methods Implementation Study. JMIR Formative Research. https://doi.org/10.2196/86309
