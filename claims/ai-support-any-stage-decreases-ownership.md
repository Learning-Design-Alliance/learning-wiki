---
type: claim
title: Any AI writing support decreases feelings of ownership compared to no AI support, with ownership following a gradient by stage (highest with no AI, then planning, revision, and AI-generated draft lowest).
description: Any AI writing support decreases feelings of ownership compared to no AI support, with ownership following a gradient by stage (highest with no AI, then planning, revision, and AI-generated draft lowest).
id: ai-support-any-stage-decreases-ownership
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
source_checked: 2026-12-24
sources:
  - id: c1-contrast
    title: c1-contrast
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: ownership-means
    title: ownership-means
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Any AI writing support decreases feelings of ownership compared to no AI support, with ownership following a gradient by stage (highest with no AI, then planning, revision, and AI-generated draft lowest).

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3`
> **Currency** · no dated study recorded · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q3 i?` Introducing any AI support significantly lowered ownership relative to no AI support (+1.36 Likert points, p<.001). [→ c1-contrast](#c1-contrast)
`q3 i?` Ownership followed a stage gradient: no ai highest (6.74), ai plan 6.30, ai revision 5.57, ai draft lowest (4.29). [→ ownership-means](#ownership-means)

## Evidence

### c1-contrast

Katy Ilonka Gero, Tao Long, Carly Schnitzler, and Paramveer S. Dhillon. 2026. From Planning to Revision: How AI Writing Support at Different Stages Alters Ownership. In Designing Interactive Systems Conference (DIS '26), June 13–17, 2026, Singapore, Singapore. ACM, New York, NY, USA. https://doi.org/10.1145/3800645.3813003

`q3 · i?` · `causal · r2`

Pre-planned contrast C1 from a between-subjects experiment (n=253, four conditions) on the 7-point ownership item own_primary, using prompt-adjusted means and robust standard errors. The contrast showed "no AI support had significantly higher ownership than when any AI assistance is introduced." No standardized effect size was printed.

> "The contrastC1(no-aivs. the average of all AI stages) was +1.36Lik-ert points (𝑝<. 001), indicating no AI support had significantly higher ownership than when any AI assistance is introduced."

### ownership-means

Katy Ilonka Gero, Tao Long, Carly Schnitzler, and Paramveer S. Dhillon. 2026. From Planning to Revision: How AI Writing Support at Different Stages Alters Ownership. In Designing Interactive Systems Conference (DIS '26), June 13–17, 2026, Singapore, Singapore. ACM, New York, NY, USA. https://doi.org/10.1145/3800645.3813003

`q3 · i?` · `causal · r2`

Prompt-adjusted condition means on the 1–7 ownership scale from the same experiment: "ai plan remained relatively high (6.30), ai revision was lower (5.57), and ai draft was lowest (4.29)"; no ai was highest at 6.74. Means are descriptive; only the contrast tests were inferential.

> "Ownership decreased with AI assistance and followed a clear gradient by stage: ai plan remained relatively high (6.30), ai revision was lower (5.57), and ai draft was lowest (4.29)."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does producing work with AI help lower people's sense that the work is their own?* This table gathers the studies behind this claim and the 8 narrower claims that bear on it: **7 distinct studies** (6 causal, 1 associational), `q1`–`q3`, 2 of 7 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [c1-contrast](https://doi.org/10.1145/3800645.3813003) | q3 · causal · r2 | i? | this claim; [AI support during drafting lowers ownership substantially more than support during plannin](drafting-support-largest-ownership-decrease.md) (qualifies) |
| [Bergh 2026](https://doi.org/10.48550/arxiv.2609.21194) | q3 · causal · r2 | i3 | [ChatGPT-assisted students reported substantially lower ownership of their submitted code a](chatgpt-lower-code-ownership.md) (supports) |
| [Ma 2026](https://doi.org/10.3390/bs16112080) | q3 · causal · r2 | i3; i? | [Revising an AI-generated draft causally lowers teachers' psychological ownership of the in](ai-revision-lowers-ownership-experiment.md) (supports); [Career calling amplifies the negative effect of AI-assisted revision on psychological owne](calling-amplifies-ai-ownership-cost-task.md) (qualifies) |
| [Nataliya Kosmyna 2025](https://doi.org/10.48550/arxiv.2506.08872) | q2 · causal · r1 | i? | [LLM-group participants reported low ownership of their essays and fell behind in their abi](llm-group-low-ownership-poor-quoting-own-essays.md) (supports) |
| [Christenson 2026](https://doi.org/10.18653/v1/2026.bea-1.48) | q2 · causal · r1 | i? | [Limited LLM access yields higher perceived ownership than unlimited access, with 62.5% vs.](limited-llm-access-higher-essay-ownership.md) (supports) |
| [Stefana Broadbent 2026](https://doi.org/10.48550/arxiv.2607.17094) | q2 · associational · r1 | i? | [Prototype generation is the only GenAI activity significantly associated with perceived lo](prototype-generation-linked-ownership-loss.md) (qualifies) |
| [Alshehri OAO 2026](https://doi.org/10.3389/fpsyg.2026.1830103) | q1 / q2 · causal · r2 | i? | [Experimental-group students framed AI as a flexible writing scaffold supporting their own ](ai-scaffold-authorship-retained-theme1.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [AI severs the correlation between artefact quality and cognitive engagement, breaking the artefact-as-proxy for learning](ai-breaks-artefact-as-proxy.md) — the general claim this finding bears on, with the studies behind it
- [Essay quality was highest for AI-generated drafts and lowest with no AI, negatively correlated with ownership, suggesting an ownership-quality tradeoff.](ai-draft-quality-ownership-tradeoff.md) — related
- [AI support during drafting lowers ownership substantially more than support during planning or revision, and planning support preserves more ownership than revision support.](drafting-support-largest-ownership-decrease.md) — possibly the same claim (merge candidate)
- [AI support shifts perceived attribution of ideas and text toward the AI, most strongly for AI-generated drafts, and an AI draft based on the writer's own outline contributed more ideas than expected (27%).](ai-stage-shifts-idea-text-attribution.md) — related
- [Planning-stage AI ideas were often redundant with or rejected in favor of writers' own ideas: idea attribution was 17.8% among users versus 2.9% among non-users, but ownership did not differ between users and non-users within ai plan.](planning-ai-ideas-redundant-unused.md) — related
- [Prototype generation is the only GenAI activity significantly associated with perceived loss of creativity or ownership](prototype-generation-linked-ownership-loss.md) — reports the opposite
- [ChatGPT-assisted students reported substantially lower ownership of their submitted code across self-attributed ownership, psychological ownership, and authorship attribution](chatgpt-lower-code-ownership.md) — related
- [Revising an AI-generated draft causally lowers teachers' psychological ownership of the instructional product compared with independent creation](ai-revision-lowers-ownership-experiment.md) — a narrower finding that bears on this claim
