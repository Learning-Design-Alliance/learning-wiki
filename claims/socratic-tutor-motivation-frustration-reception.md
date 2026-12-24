---
type: claim
title: Withholding direct answers frustrated some pre-service teachers, while an updated tutor with adaptive scaffolding received an overwhelmingly positive reception from approximately 95 in-service teachers
description: Withholding direct answers frustrated some pre-service teachers, while an updated tutor with adaptive scaffolding received an overwhelmingly positive reception from approximately 95 in-service teachers
id: socratic-tutor-motivation-frustration-reception
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: mixed
newest_evidence: 2025
source_checked: 2026-12-22
sources:
  - id: eugenio-tufino-2025
    resource: "https://doi.org/10.1142/s2661339525500143"
    title: "Eugenio Tufino. (2025). NotebookLM as a Socratic physics tutor: Design and preliminary observations of a RAG-based tool. arXiv preprint. [doi:10.1142/s2661339525500143](https://doi.org/10.1142/s2661339525500143)"
    author: Eugenio Tufino
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Withholding direct answers frustrated some pre-service teachers, while an updated tutor with adaptive scaffolding received an overwhelmingly positive reception from approximately 95 in-service teachers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-22 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` In a first demonstration with AI-literate pre-service teachers aged 23-42, some participants became frustrated when the tutor repeatedly withheld a direct solution. [→ Eugenio Tufino 2025](#eugenio-tufino-2025)
`q2 i?` In a second session with approximately 95 in-service teachers interacting with the updated tutor, reception was overwhelmingly positive and the session served as a successful technical test of scalability. [→ Eugenio Tufino 2025](#eugenio-tufino-2025)

## Evidence

### Eugenio Tufino 2025

Eugenio Tufino. (2025). NotebookLM as a Socratic physics tutor: Design and preliminary observations of a RAG-based tool. arXiv preprint. [doi:10.1142/s2661339525500143](https://doi.org/10.1142/s2661339525500143)

`q2 · i?` · `design · r2`

Two sequential demonstration settings: an in-depth activity with pre-service teachers (aged 23-42) where frustration at withheld solutions was observed, then a brief webinar with approximately 95 in-service teachers on electromagnetic induction problems using the updated manual.

> "The reception from this second group, which interacted with the updated tutor, was overwhelmingly positive, with many expressing surprise and enthusiasm for the Socratic interaction. This session also served as a successful technical test of the system’s scalability."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does a tutor that withholds the answer frustrate learners or put them off?* This table gathers the studies behind this claim and the 4 narrower claims that bear on it: **5 distinct studies** (4 causal, 1 design), `q2`–`q3`, 1 of 5 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Eugenio Tufino 2025](https://doi.org/10.1142/s2661339525500143) | q2 · design · r2 | i? | this claim |
| [Hou 2026](https://doi.org/10.48550/arxiv.2609.22993) | q3 · causal · r2 | i? | [Frustration under the contingent tutor sat between the answer-on-request assistant and the](contingent-tutor-frustration-between-baselines.md) (supports) |
| [Alexandre Clin Deffarges 2026](https://doi.org/10.48550/arxiv.2609.00584) | q2 · causal · r2 | i? | [Socratic-mode participants progressively disengaged from the chatbot: message counts decli](socratic-mode-progressive-disengagement.md) (supports) |
| [Madeleine Eastwood 2026](https://doi.org/10.48550/arxiv.2609.29995) | q3 · causal · r2 | i? | [Students rate the Socratic + Full Context AI TA significantly lowest for perceived support](socratic-full-context-ai-ta-lowest-task-completion-rating.md) (supports) |
| Asher 2026 | q3 · causal · r3 | i1 | [Socratic tutoring lowered perceived cost and frustration despite the extra time, contrary ](socratic-tutoring-lowers-cost-frustration.md) (counts against) |
<!-- synthesis:end -->

## Discussion


## Learner Variables
- [Achievement Emotions](../learner-variables/achievement-emotions.md) — outcome: measured as an outcome of the instruction studied

## Related Claims
- [A NotebookLM-based tutor configured with a Training Manual and teacher-curated sources can facilitate Socratic dialogue for conceptual physics problems](notebooklm-socratic-tutor-facilitates-dialogue.md) — related
- [Classroom deployments report faster help and higher perceived understanding when assistance emphasizes explanation, pseudocode, and staged hints while withholding final solutions by default](tutoring-deployment-outcome-signals.md) — a broader claim this one bears on
- [Frustration under the contingent tutor sat between the answer-on-request assistant and the question-only tutor](contingent-tutor-frustration-between-baselines.md) — related
- [The chatbot often provided more scaffold types than requested, and supplying classified question scope to the chatbot raised scaffold precision above .60](chatbot-over-helping-scaffold-precision.md) — related
- [A role-engineered Gemini Gem engages students in Socratic dialogue where a standard, non-customized Gemini model provides the complete solution directly](role-engineered-gem-socratic-vs-standard-gemini.md) — related
- [Informal student observations suggest withholding standard formulas shifted attention to graphical structure, but the article reports no controlled learning-outcome evidence](rc-black-box-informal-student-observations.md) — related
- [Some students found being forced to do scaffolding in the Assistment system sometimes frustrating](forced-scaffolding-sometimes-frustrating.md) — related
