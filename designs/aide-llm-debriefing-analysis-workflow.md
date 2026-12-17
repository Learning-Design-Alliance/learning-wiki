---
type: design
id: aide-llm-debriefing-analysis-workflow
title: "AIDE workflow: audio-recorded debriefings transcribed, analyzed individually by an LLM with a standardized DASH prompt, then synthesized in a cross-debriefing aggregate feedback report"
description: "The AIDE workflow is a pipeline for AI-assisted debriefing evaluation: debriefings are audio-recorded and transcribed with speech recognition software, transcripts are anonymized, and each is submitted individually th..."
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-17
sources:
  - id: pico-julien-2026
    resource: "https://doi.org/10.2196/101797"
    title: "Pico Julien, Bouhadiba Tarikeddine, Jazestani Shiva, Zhu Eric, Nguyen Ba-Khang, Baroudi Reda, Dababneh Said, Tanoubi Issam. (2026). Use of Large Language Models for Structured Quantitative and Qualitative Analysis of Simulation Debriefings Using the DASH Framework (AIDE Study): Prospective Observational Study. JMIR Formative Research. https://doi.org/10.2196/101797"
    author: Pico Julien, Bouhadiba Tarikeddine, Jazestani Shiva, Zhu Eric, Nguyen Ba-Khang, Baroudi Reda, Dababneh Said, Tanoubi Issam
---

# AIDE workflow: audio-recorded debriefings transcribed, analyzed individually by an LLM with a standardized DASH prompt, then synthesized in a cross-debriefing aggregate feedback report

> **Design** · [All designs](index.md)
> **Evidence** · 3 claims (3 for) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
The AIDE workflow is a pipeline for AI-assisted debriefing evaluation: debriefings are audio-recorded and transcribed with speech recognition software, transcripts are anonymized, and each is submitted individually through the ChatGPT web interface with the same standardized prompt and reference materials (the original DASH publication, the official DASH score sheet, and peer-reviewed DASH articles). The model generates structured qualitative outputs — global rating, strengths, areas for improvement, and supporting excerpts — for each debriefing, and a cross-debriefing analysis (N=30) produces a single aggregate feedback report provided to the instructor at the end of the study rather than after each debriefing.

## Design Implications

### Context
#### Requirements
- Debriefings must have complete and technically usable audio recordings and coherent transcripts before analysis
#### Constraints
- The DASH Rater's Handbook was not provided to the model
- No API or custom model parameters were used; analyses ran through the web interface

### Target Learners
- anesthesia residents in postgraduate years 2 and 4
- simulation instructors

### Learning Goals
- improving debriefing quality in simulation-based education
- instructor reflection and faculty development

### Claims

- [Llm Dash Debriefing Analysis Feasibility](../claims/llm-dash-debriefing-analysis-feasibility.md) [+M]
- [Cross-debriefing analysis of AI-generated evaluations identified recurring patterns: consistent learner engagement alongside recurring weaknesses in debriefing structure and strategies for future performance](../claims/cross-debriefing-recurring-patterns.md) [+W]
- [AI-generated DASH ratings differentiated debriefing elements: four engagement-related elements had median ratings of 6, while structuring the debriefing had the lowest median rating of 4](../claims/ai-dash-rating-profile-structure-lowest.md) [+W]

## Sequence
<!-- One line per phase: the element it uses (learning-design-spec resolves an element to the packs that realise it). Written by sequence_designs.py where two models agreed on the element. -->
1. **Debrief** (reflective conversation): [Debrief](../elements/debrief.md). Instructors run the simulation debriefing that the workflow captures and evaluates.
2. **Prepare transcripts** (prepare data): no wiki element named. Recordings are transcribed and anonymized so each debriefing can be analyzed.
3. **Submit transcript** (submit work): [Submission](../elements/submission.md). Each anonymized transcript is submitted through ChatGPT with the same standardized DASH prompt and reference materials.
4. **DASH analysis** (assess performance): [Assess performance](../elements/assess-performance.md). The model rates each debriefing and lists strengths, areas for improvement, and supporting excerpts.
5. **Aggregate report** (deliver feedback): [Provide Feedback](../elements/provide-feedback.md). Cross-debriefing results are synthesized into one aggregate feedback report given to the instructor at the end of the study.

## Related Designs
- 

## Examples
-

## Key Sources
- Pico Julien, Bouhadiba Tarikeddine, Jazestani Shiva, Zhu Eric, Nguyen Ba-Khang, Baroudi Reda, Dababneh Said, Tanoubi Issam. (2026). Use of Large Language Models for Structured Quantitative and Qualitative Analysis of Simulation Debriefings Using the DASH Framework (AIDE Study): Prospective Observational Study. JMIR Formative Research. https://doi.org/10.2196/101797
