---
type: claim
title: "Refined prompts raised multi-label Bloom's Taxonomy micro-F1 from 0.687 to 0.893 on 1,000 held-out learning outcomes"
description: "Refined prompts raised multi-label Bloom's Taxonomy micro-F1 from 0.687 to 0.893 on 1,000 held-out learning outcomes"
id: prompt-refinement-raises-bloom-micro-f1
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
    rigour: 2
---

# Refined prompts raised multi-label Bloom's Taxonomy micro-F1 from 0.687 to 0.893 on 1,000 held-out learning outcomes

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` An executor prompted via labeled-error feedback achieved higher held-out micro-F1 across six Bloom's levels than the baseline prompt, with executor weights fixed. [→ Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026](#josh-dean-karan-patel-gaurangi-raul-yu-zheng-lin-jesus-pacheco-sicong-shao-shalaka-satam-soheil-salehi-pratik-satam-2026)

## Evidence

### Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026

Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293

`q2 · i?` · `causal · r2`

Numerical evaluation on a held-out test split of 1,000 learning outcomes, comparing baseline and selected prompts after refinement on 70 labeled examples. The optimized prompt showed "an absolute improvement of 0.206" in micro-F1. No inferential test was reported.

> "the optimized prompt Popt achieved a micro-F1 score of 0.893 compared with 0.687 for the baseline prompt P0, representing an absolute improvement of 0.206 (a 30.00% relative increase)"

## Discussion


## Related Claims
- [Exact-match subset accuracy for six-level Bloom classification rose from 0.418 to 0.636 in one single-group pre-test/post-test evaluation of held-out outcomes](prompt-refinement-raises-bloom-subset-accuracy.md) — related
- [Feedback-driven prompt refinement reduced affective mean absolute error against a model-generated reference from 0.742 to 0.702 on 100 held-out EduTalk dialogues](prompt-refinement-reduces-affective-trajectory-mae.md) — related
- [Prompt refinements targeting inter-label confusion yield superior recall rates for challenging dialogue act labels, including Command (F1 raised to 0.75) and Other (GPT-4 recall 0.67 vs. T5 0.54).](prompt-refinements-improve-recall-challenging-dialogue-acts.md) — related
- [Prompt refinement reduced affective-generation variability, with mean generation standard deviation falling from 0.307 to 0.238 on held-out dialogues](prompt-refinement-reduces-affective-generation-variability.md) — related
- [Zero-shot GPT-4 with iterative prompt engineering achieves 77.30% dialogue act recognition accuracy, outperforming fine-tuned T5, CRF, and BLSTM baselines on a held-out test set.](gpt4-zero-shot-dialogue-act-recognition-outperforms-t5-baselines.md) — related
- [Iterative prompt engineering stages progressively improve GPT-3.5 dialogue act recognition accuracy from 0.369 to 0.631 on the training set.](iterative-prompt-engineering-improves-gpt-dialogue-act-accuracy.md) — related
