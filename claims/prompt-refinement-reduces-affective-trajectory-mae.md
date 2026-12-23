---
type: claim
title: Feedback-driven prompt refinement reduced affective mean absolute error against a model-generated reference from 0.742 to 0.702 on 100 held-out EduTalk dialogues
description: Feedback-driven prompt refinement reduced affective mean absolute error against a model-generated reference from 0.742 to 0.702 on 100 held-out EduTalk dialogues
id: prompt-refinement-reduces-affective-trajectory-mae
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: josh-dean-karan-patel-gaurangi-raul-yu-zheng-lin-jesus-pacheco-sicong-shao-shalaka-satam-soheil-salehi-pratik-satam-2026
    resource: "https://arxiv.org/abs/2611.28293"
    title: "Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293"
    author: Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# Feedback-driven prompt refinement reduced affective mean absolute error against a model-generated reference from 0.742 to 0.702 on 100 held-out EduTalk dialogues

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Optimized prompts reduced mean absolute error of sentiment-trajectory estimates against a deterministic LLM reference on held-out conversations, without executor parameter updates. [→ Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026](#josh-dean-karan-patel-gaurangi-raul-yu-zheng-lin-jesus-pacheco-sicong-shao-shalaka-satam-soheil-salehi-pratik-satam-2026)

## Evidence

### Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026

Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293

`q2 · i?` · `causal · r1`

Numerical evaluation on a held-out split of 100 non-overlapping EduTalk dialogues comparing initial and selected executor prompts. The optimized prompt "reduced the Mean Absolute Error (MAE)" from 0.742 to 0.702, a 5.39% relative reduction. No inferential test or confidence interval was reported.

> "the optimized prompt Popt reduced the Mean Absolute Error (MAE) relative to the deterministic reference trajectory from 0.742 to 0.702, representing a 5.39% relative error reduction"

## Discussion


## Related Claims
- Case analyses of two EduTalk dialogues descriptively illustrate affective trajectory patterns and run-to-run variability under the refined procedure — related
- [Refined prompts raised multi-label Bloom's Taxonomy micro-F1 from 0.687 to 0.893 on 1,000 held-out learning outcomes](prompt-refinement-raises-bloom-micro-f1.md) — related
- [Prompt refinement reduced affective-generation variability, with mean generation standard deviation falling from 0.307 to 0.238 on held-out dialogues](prompt-refinement-reduces-affective-generation-variability.md) — related
- [Iterative persona refinement against reference answers achieved over 90% VSP response accuracy](vsp-persona-response-accuracy-over-90.md) — a broader claim this one bears on
- [Exact-match subset accuracy for six-level Bloom classification rose from 0.418 to 0.636 in one single-group pre-test/post-test evaluation of held-out outcomes](prompt-refinement-raises-bloom-subset-accuracy.md) — related
