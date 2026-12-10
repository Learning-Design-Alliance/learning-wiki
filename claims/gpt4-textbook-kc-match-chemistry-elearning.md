---
type: claim
title: "GPT-4's simulated textbook strategy matched author-assigned KCs for significantly more Chemistry than E-Learning MCQs"
description: "GPT-4's simulated textbook strategy matched author-assigned KCs for significantly more Chemistry than E-Learning MCQs"
id: gpt4-textbook-kc-match-chemistry-elearning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2024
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

# GPT-4's simulated textbook strategy matched author-assigned KCs for significantly more Chemistry than E-Learning MCQs

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The simulated textbook strategy's KC match rate was significantly higher for Chemistry (42/80, 52%) than for E-Learning (28/80, 35%) questions. [→ Moore et al. 2024](#moore-et-al-2024)

## Evidence

### Moore et al. 2024

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q2 · i?` · `design · r2`

Comparison of GPT-4-generated KCs against author-assigned gold-standard labels for 80 Chemistry and 80 E-Learning MCQs, each mapped to a single KC; the two-proportion z-test "revealed a significant difference (Z=2.698, p=.007)", with Chemistry at 42/80 (52%) and E-Learning at 28/80 (35%).

> "Our two-proportion z-test comparing the KC match rates of the simulated textbook strategy for Chemistry (42/80, 52%) and E-Learning (28/80, 35%) questions revealed a significant difference (Z=2.698, p=.007)."

## Discussion


## Related Claims
- [No significant association between domain and KC matching outcome categories](no-domain-association-matching-outcomes.md) — reports the opposite
- [Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none](llm-top-five-kc-suggestions-partial-match.md) — related
