---
type: claim
title: Exact-match subset accuracy for six-level Bloom classification rose from 0.418 to 0.636 in one single-group pre-test/post-test evaluation of held-out outcomes
description: Exact-match subset accuracy for six-level Bloom classification rose from 0.418 to 0.636 in one single-group pre-test/post-test evaluation of held-out outcomes
id: prompt-refinement-raises-bloom-subset-accuracy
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

# Exact-match subset accuracy for six-level Bloom classification rose from 0.418 to 0.636 in one single-group pre-test/post-test evaluation of held-out outcomes

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Held-out exact-match accuracy across all six Bloom label vectors rose from pre-test to post-test, in one single-group pre-test/post-test evaluation. [→ Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026](#josh-dean-karan-patel-gaurangi-raul-yu-zheng-lin-jesus-pacheco-sicong-shao-shalaka-satam-soheil-salehi-pratik-satam-2026)

## Evidence

### Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026

Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293

`q2 · i?` · `causal · r1`

Second reported measure of the same 1,000-outcome held-out Bloom classification evaluation, requiring exact matches across all labels for an outcome. The optimized prompt yielded "an absolute improvement of 0.218". The article reports no test statistic for this increase.

> "subset exact-match accuracy increased from 0.418 to 0.636, representing an absolute improvement of 0.218 (a 52.15% relative increase)"

## Discussion


## Related Claims
- [Refined prompts raised multi-label Bloom's Taxonomy micro-F1 from 0.687 to 0.893 on 1,000 held-out learning outcomes](prompt-refinement-raises-bloom-micro-f1.md) — related
- [Under Chain-of-Thought prompting, higher Bloom-level classification accuracy correlates with lower category consistency in generated questions](negative-correlation-classification-catcons.md) — related
- [Feedback-driven prompt refinement reduced affective mean absolute error against a model-generated reference from 0.742 to 0.702 on 100 held-out EduTalk dialogues](prompt-refinement-reduces-affective-trajectory-mae.md) — related
