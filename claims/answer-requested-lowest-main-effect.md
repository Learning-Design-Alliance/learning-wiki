---
type: claim
title: "In artificial action logs, \"answer requested\" yields the lowest average predicted probability of a correct end-of-unit response, below even \"wrong response\""
description: "In artificial action logs, \"answer requested\" yields the lowest average predicted probability of a correct end-of-unit response, below even \"wrong response\""
id: answer-requested-lowest-main-effect
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: weak
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: lu-2024
    resource: "https://doi.org/10.31219/osf.io/3k7z2"
    title: "Lu, Y., Tong, L., & Cheng, Y. (2024). Advanced Knowledge Tracing: Incorporating Process Data and Curricula Information via an Attention-Based Framework for Accuracy and Interpretability. Journal of Educational Data Mining, 16(2). https://osf.io/mdpzc/ [doi:10.31219/osf.io/3k7z2](https://doi.org/10.31219/osf.io/3k7z2)"
    author: "Lu, Y., Tong, L., & Cheng, Y."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In artificial action logs, "answer requested" yields the lowest average predicted probability of a correct end-of-unit response, below even "wrong response"

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Simulated action logs composed of a single action type show "answer requested" produces the lowest average probability of correct end-of-unit responses, lower than "wrong response". [→ Lu 2024](#lu-2024)

## Evidence

### Lu 2024

Lu, Y., Tong, L., & Cheng, Y. (2024). Advanced Knowledge Tracing: Incorporating Process Data and Curricula Information via an Attention-Based Framework for Accuracy and Interpretability. Journal of Educational Data Mining, 16(2). https://osf.io/mdpzc/ [doi:10.31219/osf.io/3k7z2](https://doi.org/10.31219/osf.io/3k7z2)

`q2 · i? · the article prints no effect size for this finding` · `design · r2`

Simulation with artificial action logs built from the top 100 popular in-unit problems, using Model 1 without action features and student/class embeddings (Figure 3). "Correct response" gave the highest and "open response" the second-highest average probability.

> "Conversely, the action type “answer requested” results in the lowest average probability, even lower than that of “wrong response.”"

## Discussion


## Related Claims
- [A wrong response preceding a help request is associated with a higher predicted probability of a correct end-of-unit response than the request alone](wrong-then-request-joint-effect-higher.md) — related
- [NCA scores of IIU input vectors order action types identically to the main-effects ordering (Spearman's ρ = 1)](nca-scores-align-with-main-effects.md) — related
- [Single instances of help-seeking actions (answer requested, explanation requested) carry more predictive information than single correct or open responses (ISA)](isa-help-seeking-more-informative-than-correct-response.md) — related
- [Successful students showed significantly higher engagement action counts in in-unit assignments, while struggling students requested more hints, answers and explanations.](struggling-students-request-more-hints-answers-explanations.md) — related
- [Elaborated help predicts achievement in collaborative groups, while unrequested explanations are usually negatively related to achievement](elaborated-help-achievement-collaborative-groups.md) — related
