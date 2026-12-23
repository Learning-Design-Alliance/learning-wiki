---
type: claim
title: "In LLM tutoring of a simulated student, higher-scoring dialogs used fewer step-by-step instructions and more exploratory questions, with more praise in the last turn"
description: "In LLM tutoring of a simulated student, higher-scoring dialogs used fewer step-by-step instructions and more exploratory questions, with more praise in the last turn"
id: successful-dialogs-fewer-stepwise-more-exploratory
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: unggi-lee-2026
    resource: "https://doi.org/10.48550/arXiv.2605.27088"
    title: "Unggi Lee, Minchul Shin, Yeil Jeong, Sookbun Lee, Jeongsu Moon, Kyungtae Joo, Eunjoo Lee, Hoilym Kwon. (2026). LLMs Are Already Good Tutors: Training-Free Prompt Optimization for Pedagogical Math Tutoring. arXiv preprint. [doi:10.48550/arXiv.2605.27088](https://doi.org/10.48550/arXiv.2605.27088)"
    author: Unggi Lee, Minchul Shin, Yeil Jeong, Sookbun Lee, Jeongsu Moon, Kyungtae Joo, Eunjoo Lee, Hoilym Kwon
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In LLM tutoring of a simulated student, higher-scoring dialogs used fewer step-by-step instructions and more exploratory questions, with more praise in the last turn

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` With a simulated student (LLaMA-3.1-8B), successful dialogs (top 25% on the reward score Rtotal) deploy fewer Step-by-step instructions early (−4.0pp at T1) and at closure (−4.0pp at T5), substituting more Exploratory questions (+1.2pp at T1, +2.6pp at T5) and more Praise (+2.3pp at T5). [→ Unggi Lee 2026](#unggi-lee-2026)

## Evidence

### Unggi Lee 2026

Unggi Lee, Minchul Shin, Yeil Jeong, Sookbun Lee, Jeongsu Moon, Kyungtae Joo, Eunjoo Lee, Hoilym Kwon. (2026). LLMs Are Already Good Tutors: Training-Free Prompt Optimization for Pedagogical Math Tutoring. arXiv preprint. [doi:10.48550/arXiv.2605.27088](https://doi.org/10.48550/arXiv.2605.27088)

`q2 · i?` · `causal · r2`

Success-vs-failure analysis (§4.6, Figure 5 right): per-turn frequency differences between top-25% and bottom-25% dialogs within the high-performance method group. All dialogs used a simulated student, not real learners. The article reads this as eliciting understanding through questions rather than dictating procedure.

> "Successful dialogs deploy fewer Step-by-step instructions early (−4.0pp at T1, −2.2pp at T2) and at closure (−4.0pp at T5), substituting more Exploratory questions (+1.2pp at T1, +2.6pp at T5) and more Praise (+2.3pp at T5)."

## Discussion


## Related Claims
- [The positive correlation between tutor Praise rate and total reward is concentrated in NoThink dialogs and localized to closing turns, with null or negative effects under Think variants](praise-reward-correlation-nothink-late-turns.md) — related
- [In LLM tutoring of a simulated student, higher-scoring prompt-optimization methods kept scaffolding across turns while lower-scoring ones did more of the work for the student](sustained-scaffolding-differentiates-method-performance.md) — related
