---
type: claim
title: "GenAI models differ in how leniently they grade the same answers, with GPTo1, PaLM2 and Claude3 giving higher marks than Llama2, Mistral7B and Cohere"
description: "GenAI models differ in how leniently they grade the same answers, with GPTo1, PaLM2 and Claude3 giving higher marks than Llama2, Mistral7B and Cohere"
id: genai-grade-differences-wilcoxon
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: pecuchova-2025
    resource: "https://doi.org/10.1007/s40593-025-00517-2"
    title: "Pecuchova, J., Benko, Ľ., & Drlik, M. (2025). Automated Grading of Open-Ended Questions in Higher Education Using GenAI Models. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-025-00517-2"
    author: "Pecuchova, J., Benko, Ľ., & Drlik, M."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# GenAI models differ in how leniently they grade the same answers, with GPTo1, PaLM2 and Claude3 giving higher marks than Llama2, Mistral7B and Cohere

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The Friedman test showed statistically significant differences among models' scores, and Wilcoxon tests with Bonferroni correction found that GPTo1 gives higher marks than Llama2, Mistral7B and Cohere but marks comparable to those of PaLM2 and Claude3, which also mark higher than the other three. [→ Pecuchova 2025](#pecuchova-2025)
`q2 i?` Llama2, Mistral7B and Cohere showed no significant grade differences with near-zero RBC values, indicating practical equivalence at grade level. [→ Pecuchova 2025](#pecuchova-2025)

## Evidence

### Pecuchova 2025

Pecuchova, J., Benko, Ľ., & Drlik, M. (2025). Automated Grading of Open-Ended Questions in Higher Education Using GenAI Models. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-025-00517-2

`q2 · i?` · `design · r2`

Non-parametric comparisons in the evaluation phase (Friedman ANOVA N = 1885, df = 10, p < 0.01; Wilcoxon with Bonferroni correction); a negative RBC of -0.2791 suggested "GPTo1 grades with better marks than Cohere", while it "performs comparably to PaLM2 and Claude3".

> "On the other hand, GPTo1 performs comparably to PaLM2 and Claude3 ( p > 0.05)."

## Discussion

## Related Claims

- [Eighteen LLMs differed in how strictly they graded programming submissions, and all gave lower average grades than the teachers](llms-differ-liberal-restrictive-balanced-grading-styles.md) — the general claim this finding bears on, with the studies behind it
- [Claude3 and PaLM2 show substantial agreement but fall short on identifying failing grades](claude3-palm2-substantial-agreement-failing-grades.md) — related
- [Statistical tests show significant grading differences among nearly all pairs of LLMs, with only 7 of 153 pairs statistically indistinguishable](friedman-posthoc-llm-grading-pairs-differ.md) — possibly the same claim (merge candidate)
- [The omnibus ANOVA on total QM score did not reach conventional significance, though a Friedman test suggested an overall difference with no significant pairwise Wilcoxon comparisons](total-qm-score-omnibus-nonsignificant-friedman-significant.md) — related
- [Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations](llm-blind-grading-lenient-hallucinations.md) — related
