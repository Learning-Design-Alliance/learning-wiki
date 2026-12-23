---
type: claim
title: Few-shot prompting is not significantly associated with LLM–human agreement on TOEFL11
description: Few-shot prompting is not significantly associated with LLM–human agreement on TOEFL11
id: few-shot-prompting-null-association-toefl11
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: li-2026
    resource: "https://doi.org/10.48550/arXiv.2612.17029"
    title: "Li, H., Chen, C.-H., Young-Johnson, C., Lim, S., Feng, Y., & Fan, K. (2026). LLM–Human Agreement in AES: A Meta-Analysis of Studies Using TOEFL11. Presented at the 2026 Artificial Intelligence in Measurement and Education Conference (AIME-Con), Pittsburgh, PA. [doi:10.48550/arXiv.2612.17029](https://doi.org/10.48550/arXiv.2612.17029)"
    author: "Li, H., Chen, C.-H., Young-Johnson, C., Lim, S., Feng, Y., & Fan, K."
    q: 3
    i: "?"
    kind: quant-synthesis
    rigour: 2
---

# Few-shot prompting is not significantly associated with LLM–human agreement on TOEFL11

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · quant-synthesis `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Few-shot prompting appeared positively associated with agreement relative to zero-shot prompting, but the association was not significant (β = 0.071, SE = 0.036, p = .056); equivalence was not tested. [→ Li 2026](#li-2026)

## Evidence

### Li 2026

Li, H., Chen, C.-H., Young-Johnson, C., Lim, S., Feng, Y., & Fan, K. (2026). LLM–Human Agreement in AES: A Meta-Analysis of Studies Using TOEFL11. Presented at the 2026 Artificial Intelligence in Measurement and Education Conference (AIME-Con), Pittsburgh, PA. [doi:10.48550/arXiv.2612.17029](https://doi.org/10.48550/arXiv.2612.17029)

`q3 · i?` · `quant-synthesis · r2`

Full three-level meta-regression over 89 QWK estimates from 12 studies; 70 zero-shot and 21 few-shot effect sizes. The association was "not significant" (p = .056). No standardized effect size printed.

> "Few-shot prompting appeared to be associated with higher LLM–human agreement than zero-shot prompting; however, this association was not significant (β = 0.071, SE = 0.036, p = .056)."

## Discussion


## Related Claims
- [Chain-of-thought prompting is significantly negatively associated with LLM–human agreement on TOEFL11 (β = −0.091)](cot-prompting-lower-llm-agreement-toefl11.md) — related
- [Few-shot prompting modestly improves LLM-human score agreement, inconsistently across datasets and models](few-shot-prompting-inconsistent-grading-gains.md) — related
- [Prompting with category information or few-shot examples yields limited improvement in distribution alignment, with zero-shot closest for most models](prompting-strategies-limited-alignment-gain.md) — related
- [Closed-source versus open-source model accessibility is not significantly associated with LLM–human agreement on TOEFL11](model-accessibility-null-association-toefl11.md) — related
- [Newer-generation LLMs show significantly higher agreement with human raters than older-generation models on TOEFL11 (β = 0.102)](newer-llms-higher-agreement-than-older-toefl11.md) — related
- [Heterogeneity in LLM–human agreement on TOEFL11 is distributed between studies (47.1%) and within studies (52.9%)](toefl11-qwk-heterogeneity-between-within.md) — related
