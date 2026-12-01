---
type: claim
title: The DAS model outperformed existing models for study session dropout prediction in mobile learning environments on EdNet-KT4
description: The DAS model outperformed existing models for study session dropout prediction in mobile learning environments on EdNet-KT4
id: das-outperforms-on-ednet-kt4-dropout
aliases: [das-outperformed-dropout-prediction-ednet-kt4]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-23
evidence_strength: weak
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: choi-2020
    resource: "https://doi.org/10.1007/978-3-030-52240-7_13"
    title: "Choi, Y., Lee, Y., Shin, D., Cho, J., Park, S., Lee, S., Baek, J., Bae, C., Kim, B., Heo, J. (2020). EdNet: A Large-Scale Hierarchical Dataset in Education. [doi:10.1007/978-3-030-52240-7_13](https://doi.org/10.1007/978-3-030-52240-7_13)"
    author: Choi, Y., Lee, Y., Shin, D., Cho, J., Park, S., Lee, S., Baek, J., Bae, C., Kim, B., Heo, J.
    q: 2
    i: "?"
    kind: design
    rigour: "?"
  - id: choi-et-al-2019
    resource: "https://arxiv.org/abs/1912.03072"
    title: "Youngduck Choi, Youngnam Lee, Dongmin Shin, Junghyun Cho, Seoyon Park, Seewoo Lee, Jineon Baek, Chan Bae, Byungsoo Kim, and Jaewe Heo. (2019). EdNet: A Large-Scale Hierarchical Dataset in Education. https://arxiv.org/abs/1912.03072"
    author: Youngduck Choi, Youngnam Lee, Dongmin Shin, Junghyun Cho, Seoyon Park, Seewoo Lee, Jineon Baek, Chan Bae, Byungsoo Kim, and Jaewe Heo
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# The DAS model outperformed existing models for study session dropout prediction in mobile learning environments on EdNet-KT4

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims

`q2 i?` The Deep Attentive Study Session Dropout prediction model (DAS) outperformed existing models in empirical evaluations on EdNet-KT4. [→ Choi 2020](#choi-2020)

`q2 i?` The Transformer-based Deep Attentive Study Session Dropout Prediction model (DAS) outperformed existing models when empirically evaluated on EdNet-KT4. [→ Choi et al. 2019](#choi-et-al-2019)

## Evidence

### Choi 2020

Choi, Y., Lee, Y., Shin, D., Cho, J., Park, S., Lee, S., Baek, J., Bae, C., Kim, B., Heo, J. (2020). EdNet: A Large-Scale Hierarchical Dataset in Education. [doi:10.1007/978-3-030-52240-7_13](https://doi.org/10.1007/978-3-030-52240-7_13)

`q2 · i?` · `design · r?`

The paper reports (attributing the work to reference [10]) that a study session is defined as a sequence of learning activities with intervals under 1 hour, and states that "Empirical evaluations on EdNet-KT4 showed that DAS outperformed existing models" for mobile study session dropout prediction. No statistics are printed.

> "Empirical evaluations on EdNet-KT4 showed that DAS outperformed existing models."

### Choi et al. 2019

Youngduck Choi, Youngnam Lee, Dongmin Shin, Junghyun Cho, Seoyon Park, Seewoo Lee, Jineon Baek, Chan Bae, Byungsoo Kim, and Jaewe Heo. (2019). EdNet: A Large-Scale Hierarchical Dataset in Education. https://arxiv.org/abs/1912.03072

`q2 · i?` · `design · r2`

Section 4.2 reports the first work on study session dropout prediction in mobile learning environments, defining a study session as a sequence of learning activities, and states evaluations on EdNet-KT4 'showed that DAS outperformed existing models'; no metrics are printed.

> "Based on the definition, [10] proposed a Transformer-based Deep Attentive Study Session Dropout Prediction model (DAS). Empirical evaluations on EdNet-KT4 showed that DAS outperformed existing models."

## Discussion



## Related Claims

- [Assessment Modeling, pre-trained on EdNet-KT4, achieved state-of-the-art exam score and review correctness prediction](assessment-modeling-sota-pretraining-ednet.md) — related
- [Agent-generated descriptions significantly improve prediction of student dropout in a lesson, outperforming all other measured approaches](agent-descriptions-improve-dropout-prediction.md) — related
