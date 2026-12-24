---
type: claim
title: Prompting patterns were unrelated to task performance but understanding-driven prompters with high-quality prompts showed significantly greater learning gains
description: Prompting patterns were unrelated to task performance but understanding-driven prompters with high-quality prompts showed significantly greater learning gains
id: understanding-driven-prompting-predicts-learning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: jérôme-brender-2026
    resource: "https://doi.org/10.1007/978-3-032-29763-1_37"
    title: "Jérôme Brender, Laila El-Hamamsy, Kim Uittenhove, Aitor Perez, Patrick Jermann, Francesco Mondada, and Engin Bumbacher. (2026). Reflective Dialogue or Prompt Refinement? Effects of Tutor Scaffolding on Students' Independent LLM Use for Programming. arXiv preprint. [doi:10.1007/978-3-032-29763-1_37](https://doi.org/10.1007/978-3-032-29763-1_37)"
    author: Jérôme Brender, Laila El-Hamamsy, Kim Uittenhove, Aitor Perez, Patrick Jermann, Francesco Mondada, and Engin Bumbacher
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: jérôme-brender-2026-2
    resource: "https://doi.org/10.1007/978-3-032-29763-1_37"
    title: "Jérôme Brender, Laila El-Hamamsy, Kim Uittenhove, Aitor Perez, Patrick Jermann, Francesco Mondada, and Engin Bumbacher. (2026). Reflective Dialogue or Prompt Refinement? Effects of Tutor Scaffolding on Students' Independent LLM Use for Programming. arXiv preprint. [doi:10.1007/978-3-032-29763-1_37](https://doi.org/10.1007/978-3-032-29763-1_37)"
    author: Jérôme Brender, Laila El-Hamamsy, Kim Uittenhove, Aitor Perez, Patrick Jermann, Francesco Mondada, and Engin Bumbacher
    q: 3
    i: 2
    kind: causal
    rigour: 2
---

# Prompting patterns were unrelated to task performance but understanding-driven prompters with high-quality prompts showed significantly greater learning gains

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i2` medium
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q3 i?` A Kruskal–Wallis test and regression analyses revealed no significant differences in task performance between prompting-pattern clusters. [→ Jérôme Brender 2026](#jerome-brender-2026)
`q3 i2` The Understanding-driven prompters with high-quality prompts cluster showed significantly greater learning gains than the grand mean across clusters (β = 0.72, p = 0.044). [→ Jérôme Brender 2026 (2)](#jerome-brender-2026-2)

## Evidence

### Jérôme Brender 2026

Jérôme Brender, Laila El-Hamamsy, Kim Uittenhove, Aitor Perez, Patrick Jermann, Francesco Mondada, and Engin Bumbacher. (2026). Reflective Dialogue or Prompt Refinement? Effects of Tutor Scaffolding on Students' Independent LLM Use for Programming. arXiv preprint. [doi:10.1007/978-3-032-29763-1_37](https://doi.org/10.1007/978-3-032-29763-1_37)

`q3 · i?` · `causal · r2`

Analysis of session-3 prompting-pattern clusters against practice lab task performance found no significant cluster differences, indicating "comparable task-level outcomes across different ways of interacting with the LLM."

> "A Kruskal–Wallis test, complemented by regression analy- ses, revealed no significant differences in task performance between prompting- pattern clusters."

### Jérôme Brender 2026 (2)

Jérôme Brender, Laila El-Hamamsy, Kim Uittenhove, Aitor Perez, Patrick Jermann, Francesco Mondada, and Engin Bumbacher. (2026). Reflective Dialogue or Prompt Refinement? Effects of Tutor Scaffolding on Students' Independent LLM Use for Programming. arXiv preprint. [doi:10.1007/978-3-032-29763-1_37](https://doi.org/10.1007/978-3-032-29763-1_37)

`q3 · i2` · `causal · r2`

Repeated-measures mixed-effects regression of test scores on time, cluster, and their interaction (130 observations, 65 students) found a significant time-by-cluster interaction only for the Understanding-driven prompters with high-quality prompts cluster (β = 0.72, p = 0.044); no other cluster was significant. The cluster held 8 students, who were grouped by how they chose to prompt, not assigned.

> "Students in this cluster showed significantly greater learning gains than the grand mean across clusters (β= 0.72,p= 0.044), see Figure 3."

## Studies bearing on this claim

<!-- synthesis:start -->
*Do learners who prompt to understand, and question what comes back, learn more than those who prompt for answers?* This table gathers the studies behind this claim and the 3 narrower claims that bear on it: **4 distinct studies** (3 causal, 1 theoretical), `q2`–`q3`, 1 of 4 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Jérôme Brender 2026](https://doi.org/10.1007/978-3-032-29763-1_37) | q3 · causal · r2 | i?; i2 | this claim |
| [Jingwei Yi 2026](https://doi.org/10.48550/arxiv.2607.10101) | q2 · causal · r2 | i? | [Among GPT-assisted students, proactive and critical engagement patterns are associated wit](proactive-critical-ai-engagement-higher-exam-scores.md) (supports) |
| [Brender 2025](https://doi.org/10.1007/978-3-032-03870-8_7) | q3 · causal · r2 | i? | [Students who wrote more of their prompts themselves tended to gain more, but not significa](self-generated-prompt-input-marginal-learning-association.md) (qualifies) |
| [Rummel 2026](https://doi.org/10.48550/arxiv.2609.09856) | q2 · theoretical · r3 | i? | [Active engagement with AI outputs (cross-verifying, refining prompts, revising) supports p](active-ai-engagement-depends-on-prior-knowledge.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [SG and PR tutors produced no significant differences in students' prompting-pattern distributions during guided lab use](sg-pr-tutors-similar-prompting-patterns-guided-use.md) — related
- [After the intervention, SG students were more likely than PR students to adopt understanding-driven prompting with an unconstrained LLM](sg-transfer-understanding-driven-prompting.md) — related
- [Groups with more understanding-driven prompters achieved significantly higher project understanding grades than groups with more debuggers](understanding-prompters-higher-project-understanding.md) — related
- [No significant overall difference in Learner+AI task performance across guidance types or LLM prompting, though examples and metacognitive questioning paired with an unprompted LLM showed exploratory gains](no-overall-performance-difference-guidance-llm-type.md) — related
- [SG-tutor students initially showed significantly lower task performance than PR-tutor students in session 1, with no condition differences in sessions 2 and 3](sg-lower-initial-task-performance.md) — related
