---
type: claim
title: LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA
description: LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA
id: concept-extraction-redundant-kc-labels
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-10
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: wei-2025
    resource: "https://arxiv.org/abs/2505.06469"
    title: "Wei, Yumou; Carvalho, Paulo; Stamper, John. (2025). KCluster: An LLM-based Clustering Approach to Knowledge Component Discovery. https://arxiv.org/abs/2505.06469"
    author: Wei, Yumou; Carvalho, Paulo; Stamper, John
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLM concept extraction produces excessive, redundant KC labels — 4.5 times more labels than the expert Skill model on ScienceQA

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` On ScienceQA, Concept produced 4.5 times more KC labels than the expert Skill model (549 vs. 99), reflecting excessive labels driven by word nuances. [→ Wei 2025](#wei-2025)

## Evidence

### Wei 2025

Wei, Yumou; Carvalho, Paulo; Stamper, John. (2025). KCluster: An LLM-based Clustering Approach to Knowledge Component Discovery. https://arxiv.org/abs/2505.06469

`q2 · i?` · `design · r2`

Alignment evaluation on ScienceQA: "Concept produces 4.5 times more KC labels than what is in the Skill model (549 vs. 99)", which the authors read as reaffirming that concept extraction tends to produce excessive labels with word nuances.

> "Concept produces 4.5 times more KC labels than what is in the Skill model (549 vs. 99), which reaffirms the known limitation of this approach that it tends to produce excessive labels with word nuances."

## Discussion


## Related Claims
- [KCluster attains the best alignment with expert-designed KC models across three datasets, outperforming concept extraction and embedding baselines on most clustering metrics](kcluster-best-alignment-expert-kc-models.md) — related
- [LLM KC extraction produces superfluous labels with slightly different wording for questions a teacher would label with a single KC](llm-kc-labels-superfluous-wording.md) — a narrower finding that bears on this claim
- [LLM simulated textbook KC extraction scaled to 646 MCQs fits student data significantly worse than the expert-designed KC model](llm-simulated-textbook-kc-worse-than-expert-model.md) — related
- [Most author-assigned KCs appeared within the LLM's top five suggestions, but 21% of Chemistry and 38% of E-Learning MCQs matched none](llm-top-five-kc-suggestions-partial-match.md) — related
- [Human expert evaluators preferred original dataset KCs over LLM-generated KC annotations only 5% of the time](human-evaluators-prefer-llm-kc-annotations.md) — related
- [Domain experts preferred LLM-generated KC labels over human-generated ones about two-thirds of the time across both domains](human-experts-prefer-llm-generated-kcs.md) — related
