---
type: claim
title: "Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none"
description: "Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none"
id: llm-top-five-kc-suggestions-partial-match
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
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

# Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A substantial portion of MCQs in both domains did not match any of the top five KCs suggested by the LLM: 21% in Chemistry and 38% in E-Learning. [→ Moore et al. 2024](#moore-et-al-2024)

## Evidence

### Moore et al. 2024

Steven Moore, Robin Schmucker, Tom Mitchell, and John Stamper. (2024). Automated Generation and Tagging of Knowledge Components from Multiple-Choice Questions. In Proceedings of ACM Learning @ Scale conference (L@S'24). https://doi.org/10.1145/3657604.3662030

`q2 · i?` · `design · r2`

Analysis of the top-five KC lists produced by the second prompt of each strategy against author-assigned labels; the discussion reports "21% in Chemistry and 38% in E-Learning, not matching any of the top five KCs suggested by the LLM".

> "This led to a substantial portion of MCQs in both domains, 21% in Chemistry and 38% in E-Learning, not matching any of the top five KCs suggested by the LLM."

## Discussion


## Related Claims
- [GPT-4's simulated textbook strategy matched author-assigned KCs for significantly more Chemistry than E-Learning MCQs](gpt4-textbook-kc-match-chemistry-elearning.md) — related
- [Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains](human-experts-prefer-llm-generated-kcs.md) — related
- [Iterative KC ontology induction grouped same-KC question pairs without labels, reaching 65% pair accuracy for Chemistry but only 17.5% for E-Learning](kc-ontology-induction-grouping-accuracy.md) — related
- [LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA](concept-extraction-redundant-kc-labels.md) — related
- [LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC](llm-kc-labels-superfluous-wording.md) — related
- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](llm-simulated-textbook-kc-worse-than-expert-model.md) — related
