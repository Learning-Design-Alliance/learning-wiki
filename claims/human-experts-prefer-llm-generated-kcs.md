---
type: claim
title: Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains
description: Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains
id: human-experts-prefer-llm-generated-kcs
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
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: moore-et-al-2024-2
    resource: "https://doi.org/10.1145/3657604.3662030"
    title: "Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030"
    author: Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: moore-et-al-2024-3
    resource: "https://doi.org/10.1145/3657604.3662030"
    title: "Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030"
    author: Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q3`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` Across 87 evaluated mismatched MCQs, evaluators favored LLM-generated labels in 57 cases, a statistically significant preference (p=0.017). [→ Moore et al. 2024](#moore-et-al-2024)
`q3 i?` Chemistry experts chose the LLM-generated label in 23 of 35 mismatched cases (66%) over the human-generated label. [→ Moore et al. 2024 (2)](#moore-et-al-2024-2)
`q3 i?` E-Learning experts chose the LLM-generated label in 32 of 52 mismatched cases (62%) over the human-generated label. [→ Moore et al. 2024 (3)](#moore-et-al-2024-3)

## Evidence

### Moore et al. 2024

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q3 · i?` · `design · r2`

Preference evaluation with three Chemistry and three E-Learning domain experts judging mismatched KC label pairs under KLI-aligned criteria; a two-sided binomial test found evaluators "favored the LLM-generated labels, indicating a statistically significant preference (p=0.017)".

> "For 57 out of 87 evaluated MCQs, the evaluators favored the LLM-generated labels, indicating a statistically significant preference (p=0.017)."

### Moore et al. 2024 (2)

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q3 · i?` · `design · r2`

Survey of three Chemistry experts (recruited via Prolific) on the 35 mismatched MCQs from the simulated textbook strategy; LLM labels "were chosen in 23 out of 35 cases (66%)", with human-generated labels preferred in 12 instances (34%).

> "Within the Chemistry domain, analysis of 35 MCQs revealed a clear preference for the LLM-generated KC labels, which were chosen in 23 out of 35 cases (66%), compared to human-generated labels preferred in 12 instances (34%)."

### Moore et al. 2024 (3)

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q3 · i?` · `design · r2`

The same procedure with three E-Learning instructional staff on 52 mismatched MCQs; LLM labels "were preferred in 32 cases (62%)", with human-generated labels chosen in 20 cases (38%).

> "Similarly, in the E-Learning domain, upon examining 52 MCQs, LLM-generated labels were preferred in 32 cases (62%), with human-generated labels being chosen in 20 cases (38%)."

## Discussion


## Related Claims
- [Human expert evaluators preferred original dataset KCs over LLM-generated KC annotations only 5% of the time](human-evaluators-prefer-llm-kc-annotations.md) — related
- [Blind expert verification shows no overall preference for human over LLM qualitative coding when sources are judged symmetrically](blind-verification-no-overall-human-preference.md) — related
- [Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none](llm-top-five-kc-suggestions-partial-match.md) — related
- [LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA](concept-extraction-redundant-kc-labels.md) — related
- [Human evaluation finds LLM-generated KCs more interpretable than human-written KCs, with comparable mapping precision and equal-or-greater coverage](human-evaluation-llm-generated-kc-quality.md) — related
- [LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC](llm-kc-labels-superfluous-wording.md) — related
- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](llm-simulated-textbook-kc-worse-than-expert-model.md) — related
