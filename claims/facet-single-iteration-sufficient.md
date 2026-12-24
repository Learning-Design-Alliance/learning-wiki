---
type: claim
title: "The developers of FACET, a multi-agent worksheet generator, report that extra refinement iterations did not improve results over a single learner, teacher and evaluator pass"
description: "The developers of FACET, a multi-agent worksheet generator, report that extra refinement iterations did not improve results over a single learner, teacher and evaluator pass"
id: facet-single-iteration-sufficient
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: jana-gonnermann-müller-2026
    resource: "https://doi.org/10.1080/13511610.2026.2727110"
    title: "Jana Gonnermann-Müller, Jennifer Haase, Konstantin Fackeldey, Sebastian Pokutta. (2026). FACET: Teacher-Centred LLM-Based Multi-Agent Systems—Towards Personalized Educational Worksheets. Originally published 2025. [doi:10.1080/13511610.2026.2727110](https://doi.org/10.1080/13511610.2026.2727110)"
    author: Jana Gonnermann-Müller, Jennifer Haase, Konstantin Fackeldey, Sebastian Pokutta
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# The developers of FACET, a multi-agent worksheet generator, report that extra refinement iterations did not improve results over a single learner, teacher and evaluator pass

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` The developers of FACET report that they tried several iterative refinement schemes, that additional iterations did not improve the results, and that a single iteration was already sufficiently accurate; they give no figures. [→ Jana Gonnermann-Müller 2026](#jana-gonnermann-muller-2026)

## Evidence

### Jana Gonnermann-Müller 2026

Jana Gonnermann-Müller, Jennifer Haase, Konstantin Fackeldey, Sebastian Pokutta. (2026). FACET: Teacher-Centred LLM-Based Multi-Agent Systems—Towards Personalized Educational Worksheets. Originally published 2025. [doi:10.1080/13511610.2026.2727110](https://doi.org/10.1080/13511610.2026.2727110)

`q1 · i?` · `design · r2`

System-design test within the FACET multi-agent pipeline, reported in the Multi-Agent System section: the authors compared iterative refinement schemes against a single sequential pass and state that extra iterations brought no improvement. The article gives no figures for this comparison and does not say how accuracy was judged.

> "The pipeline executes se- quentially (learner→teacher→evaluator); we tested sev- eral iterative refinement schemes, but additional iterations did not improve the results; a single iteration already yielded sufficiently accurate answers."

## Discussion

## Related Claims

- [Iterative generate-then-refine with multi-axis critiques raises the share of generated simulations that pass all of the system's own critiques from 3.5% after first generation to 69.3% after 10 improvement rounds](generate-then-refine-raises-usable-simulations-3-5-to-69-3.md) — the general claim this finding bears on, with the studies behind it
- [Agent-based evaluation of FACET-generated worksheets returns consistently high, stable ratings across four learner profiles and ten iterations](facet-agent-evaluation-high-stable-ratings.md) — related
- [GenAI content generation requires iterative refinement, accurate training material, and pre-processing of image-heavy reference data](genai-content-generation-iterative-refinement-accuracy.md) — reports the opposite
- [GenAI use involves substantial hidden labor of prompting, verification, and correction that remains invisible in productivity evaluation](genai-hidden-verification-labor-invisible.md) — related
- [GenAI novices develop prompting strategies through trial and error, starting from zero-shot prompts and refining them after unsatisfactory outputs](novices-refine-prompts-trial-and-error.md) — related
- [AI-supported project-based learning at YCHS produced authentic student-designed products through iterative prompting and refinement](ai-supported-pbl-authentic-student-products.md) — related
- [Four of eleven pre-service EFL teachers described refining their ChatGPT prompts over time, but most logged questions were single prompts with no follow-up](chatgpt-inquiry-based-learning-pattern.md) — related
- [Teachers treated AI as a provisional thinking partner whose outputs required iterative adaptation rather than automatic adoption](ai-provisional-thinking-partner-iterative-design.md) — related
