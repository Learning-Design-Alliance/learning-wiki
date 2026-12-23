---
type: claim
title: MoE-Trans-MOPPO predicts physiological load of generated PE lesson plans far more accurately than general models (MSE = 2.41)
description: MoE-Trans-MOPPO predicts physiological load of generated PE lesson plans far more accurately than general models (MSE = 2.41)
id: moe-trans-moppo-load-prediction-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: haiyan-fu-2026
    resource: "https://doi.org/10.1038/s41598-026-55876-0"
    title: "Haiyan Fu. (2026). The impact of GenAI-assisted instructional design on the teaching ability of pre-service physical education teachers. Scientific Reports. https://doi.org/10.1038/s41598-026-55876-0"
    author: Haiyan Fu
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# MoE-Trans-MOPPO predicts physiological load of generated PE lesson plans far more accurately than general models (MSE = 2.41)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The proposed model reduced heart-rate prediction MSE to 2.41, an approximately 84.8% decrease versus generic GPT-4 (15.82), with highly concentrated error (SD = 0.4). [→ Haiyan Fu 2026](#haiyan-fu-2026)
`q2 i?` The model achieved peak intensity classification accuracy of 94.6%. [→ Haiyan Fu 2026](#haiyan-fu-2026)

## Evidence

### Haiyan Fu 2026

Haiyan Fu. (2026). The impact of GenAI-assisted instructional design on the teaching ability of pre-service physical education teachers. Scientific Reports. https://doi.org/10.1038/s41598-026-55876-0

`q2 · i?` · `causal · r2`

Technical performance evaluation comparing MoE-Trans-MOPPO with GPT-4, Llama 3 (8B), and Llama-SFT under 10-fold cross-validation (Fig. 7). The quote names the load-accuracy comparison; text quality (BLEU-4, ROUGE-L) was reported as comparable to GPT-4 and significantly better than Llama variants.

> "in physiological load prediction accuracy (Fig. 7c), the proposed model reduces the MSE to 2.41, a decrease of approximately 84.8% compared with generic GPT-4 (15.82); its error distribution is extremely concentrated (SD = 0.4)"

## Discussion
Problems in the article itself, found on checking this page against it: The text cites Table 5 for a rise in safety compliance from 78.5% to 98.2% that Table 5 does not contain; it says a 0.4 load weight minimises prediction error, but Table 8 prints lower errors (2.15, 1.98) at 0.6 and 0.8; the study is called quasi-experimental although students were randomised.

## Related Claims
- [MoE-Trans-MOPPO reduces lesson-plan preparation time and subjective cognitive load in pre-service PE teachers](moe-trans-moppo-reduces-preparation-time-cognitive-load.md) — related
- [MOPPO optimization raises physiological safety compliance of generated lesson plans (78.5% to 98.2%)](moppo-raises-safety-compliance-rate.md) — related
