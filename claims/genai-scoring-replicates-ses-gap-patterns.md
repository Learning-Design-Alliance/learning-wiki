---
type: claim
title: "Scored by generative AI, PISA-like creativity items showed a high-SES advantage only when students read the prompts themselves, a pattern hand-coding of the same items did not show"
description: "Scored by generative AI, PISA-like creativity items showed a high-SES advantage only when students read the prompts themselves, a pattern hand-coding of the same items did not show"
id: genai-scoring-replicates-ses-gap-patterns
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-27
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: guilherme-lichand-2026
    resource: "https://doi.org/10.1038/s41539-026-00404-y"
    title: "Guilherme Lichand, Lêticia Lopes, Sachin Allums. (2026). Reading ability conflates SES creativity gaps. npj Science of Learning. https://doi.org/10.1038/s41539-026-00404-y"
    author: Guilherme Lichand, Lêticia Lopes, Sachin Allums
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Scored by generative AI, PISA-like creativity items showed a high-SES advantage only when students read the prompts themselves, a pattern hand-coding of the same items did not show

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2` · `i0` negligible
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` When responses in Study 3 are scored by GenAI (ChatGPT with item-specific PISA-derived prompts) instead of hand-coded scores, the pattern matches Study 2: high-SES students outperform low-SES ones only when reading requirements are present. Hand-coded, the same items showed no gap when students read the prompts and a low-SES advantage when enumerators read them. [→ Guilherme Lichand 2026](#guilherme-lichand-2026)

## Evidence

### Guilherme Lichand 2026

Guilherme Lichand, Lêticia Lopes, Sachin Allums. (2026). Reading ability conflates SES creativity gaps. npj Science of Learning. https://doi.org/10.1038/s41539-026-00404-y

`q2 · i?` · `causal · r2`

Robustness analysis reported in the Supplementary Materials of Study 3, rescoring student responses with generative AI using item-specific prompts containing PISA evaluation criteria and credit-level examples; no effect sizes are printed in the main text.

> "Supplementary Materials further show that, when using GenAI instead of hand-coded scores, the patterns of SES gaps match precisely those documented in Study 2: high-SES students only outperform low-SES ones in the presence of reading requirements."

## Discussion
Problems in the article itself, found on checking this page against it: The block quotation in rct-reading-requirements-eliminate-ses-gap says the gap "is less than 1/3 (0.068 s.d.)"; the article text supplied reads "is nearly 50% lower (0.068 s.d.)", so the quotation needs replacing by hand.

## Related Claims
- [In PISA 2022-like creativity items, low-SES students scored slightly higher than high-SES students when enumerators read the prompts, and no SES gap appeared when students read them](pisa-items-ses-gap-reverses-without-reading.md) — related
- [Prompt quality and detailed scoring rubrics significantly influence the accuracy and consistency of LLM-generated grades](prompt-rubric-quality-drives-llm-grading.md) — a broader claim this one bears on
- [When enumerators read the prompts aloud, the SES gap in standard creativity measures was about half as large and no longer significant](rct-reading-requirements-eliminate-ses-gap.md) — possibly the same claim (merge candidate)
