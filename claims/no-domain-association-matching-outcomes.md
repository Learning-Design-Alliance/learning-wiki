---
type: claim
title: No significant association between domain and KC matching outcome categories
description: No significant association between domain and KC matching outcome categories
id: no-domain-association-matching-outcomes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: weak
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: moore-et-al-2024
    resource: "https://doi.org/10.1145/3657604.3662030"
    title: "Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030"
    author: Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# No significant association between domain and KC matching outcome categories

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A chi-square test of independence found no significant association between domain and the three matching outcome categories (X2(2, N=160) = 5.737, p=.057). [→ Moore et al. 2024](#moore-et-al-2024)

## Evidence

### Moore et al. 2024

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q2 · i?` · `design · r2`

Secondary chi-square test of independence over the matching outcome categories for the 160 MCQs, which "revealed no significant association between the domain and the three aforementioned matching outcome categories (X2(2, N=160) = 5.737, p=.057)"; equivalence was not tested.

> "However, a chi-square test of independence revealed no significant association between the domain and the three aforementioned matching outcome categories (X2(2, N=160) = 5.737, p=.057)."

## Discussion


## Related Claims
- [GPT-4's simulated textbook strategy matched author-assigned KCs for significantly more Chemistry than E-Learning MCQs](gpt4-textbook-kc-match-chemistry-elearning.md) — reports the opposite
- [Learning strategy (cluster membership) is independent of experimental representation condition, suggesting pre-existing learner profiles.](strategy-independent-of-condition.md) — related
