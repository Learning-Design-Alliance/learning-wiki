---
type: claim
title: "MOPPO optimization raises physiological safety compliance of generated lesson plans (78.5% to 98.2%)"
description: "MOPPO optimization raises physiological safety compliance of generated lesson plans (78.5% to 98.2%)"
id: moppo-raises-safety-compliance-rate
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
  - id: haiyan-fu-2026-2
    resource: "https://doi.org/10.1038/s41598-026-55876-0"
    title: "Haiyan Fu. (2026). The impact of GenAI-assisted instructional design on the teaching ability of pre-service physical education teachers. Scientific Reports. https://doi.org/10.1038/s41598-026-55876-0"
    author: Haiyan Fu
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# MOPPO optimization raises physiological safety compliance of generated lesson plans (78.5% to 98.2%)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Adding MOPPO optimization improved the safety compliance rate of generated plans from 78.5% to 98.2%. [→ Haiyan Fu 2026](#haiyan-fu-2026)
`q2 i?` Ablating FitRec data sharply increased load prediction error, producing serious intensity hallucination. [→ Haiyan Fu 2026 (2)](#haiyan-fu-2026-2)

## Evidence

### Haiyan Fu 2026

Haiyan Fu. (2026). The impact of GenAI-assisted instructional design on the teaching ability of pre-service physical education teachers. Scientific Reports. https://doi.org/10.1038/s41598-026-55876-0

`q2 · i?` · `causal · r2`

Ablation experiments (Fig. 8, Table 5) isolating component contributions: removing MOPPO lowered compliance to 78.5% (the value Table 8 gives for a logic-only 1.0:0.0 reward weighting); the full model reached 98.2% compliance.

> "Detailed data in Table 5 shows that the MOPPO algorithm can improve the safety compliance rate from 78.5% to 98.2%; meanwhile, it can maintain high-intensity exercise design through multi-objective balance"

### Haiyan Fu 2026 (2)

Haiyan Fu. (2026). The impact of GenAI-assisted instructional design on the teaching ability of pre-service physical education teachers. Scientific Reports. https://doi.org/10.1038/s41598-026-55876-0

`q2 · i?` · `causal · r2`

Ablation experiment results shown in Fig. 8: the w/o FitRec configuration sharply increased load prediction error, and the article characterizes this as serious intensity hallucination; removing MOPPO produced plans ignoring logical rationality of action transitions.

> "removing FitRec data (w/o FitRec) will cause a sharp increase in load prediction error, resulting in a serious intensity hallucination"

## Discussion
Problems in the article itself, found on checking this page against it: The text cites Table 5 for a rise in safety compliance from 78.5% to 98.2% that Table 5 does not contain; it says a 0.4 load weight minimises prediction error, but Table 8 prints lower errors (2.15, 1.98) at 0.6 and 0.8; the study is called quasi-experimental although students were randomised.

## Related Claims
- [MoE-Trans-MOPPO reduces lesson-plan preparation time and subjective cognitive load in pre-service PE teachers](moe-trans-moppo-reduces-preparation-time-cognitive-load.md) — related
- [MoE-Trans-MOPPO predicts physiological load of generated PE lesson plans far more accurately than general models (MSE = 2.41)](moe-trans-moppo-load-prediction-accuracy.md) — related
