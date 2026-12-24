---
type: claim
title: "MAIC's script generation function was rated slightly higher overall than two baseline methods and human-written lecture scripts"
description: "MAIC's script generation function was rated slightly higher overall than two baseline methods and human-written lecture scripts"
id: maic-funcgen-outperforms-baselines
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2024
recheck_by: 2027
sources:
  - id: jifan-yu-2024
    resource: "https://doi.org/10.48550/arxiv.2409.03512"
    title: "Jifan Yu, Zheyuan Zhang, Daniel Zhang-li, Shangqing Tu, Zhanxin Hao, Ruimiao Li, Haoxuan Li, Yuanchun Wang, Hanming Li, Linlu Gong, Jie Cao, Jiayin Lin, Jinchang Zhou, Fei Qin, Haohua Wang, Jianxiao Jiang, Lijun Deng, Yisi Zhan, Chaojun Xiao, Xusheng Dai, Xuan Yan, Nianyi Lin, Nan Zhang, Ruixin Ni, Yang Dang, Lei Hou, Yu Zhang, Xu Han, Manli Li, Juanzi Li, Zhiyuan Liu, Huiqin Liu, Maosong Sun. (2024). From MOOC to MAIC: Reshaping Online Teaching and Learning through LLM-driven Agents. Preprint. Under review. https://arxiv.org/abs/2409.03512 [doi:10.48550/arxiv.2409.03512](https://doi.org/10.48550/arxiv.2409.03512)"
    author: Jifan Yu, Zheyuan Zhang, Daniel Zhang-li, Shangqing Tu, Zhanxin Hao, Ruimiao Li, Haoxuan Li, Yuanchun Wang, Hanming Li, Linlu Gong, Jie Cao, Jiayin Lin, Jinchang Zhou, Fei Qin, Haohua Wang, Jianxiao Jiang, Lijun Deng, Yisi Zhan, Chaojun Xiao, Xusheng Dai, Xuan Yan, Nianyi Lin, Nan Zhang, Ruixin Ni, Yang Dang, Lei Hou, Yu Zhang, Xu Han, Manli Li, Juanzi Li, Zhiyuan Liu, Huiqin Liu, Maosong Sun
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# MAIC's script generation function was rated slightly higher overall than two baseline methods and human-written lecture scripts

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · not yet checked against its sources · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims
`q2 i?` MAIC-FuncGen achieved the highest overall script-generation score (4.00) among the compared configurations, ahead of two baseline methods (3.67 and 3.90) and human scripts (3.86), though not on tone. [→ Jifan Yu 2024](#jifan-yu-2024)

## Evidence

### Jifan Yu 2024

Jifan Yu, Zheyuan Zhang, Daniel Zhang-li, Shangqing Tu, Zhanxin Hao, Ruimiao Li, Haoxuan Li, Yuanchun Wang, Hanming Li, Linlu Gong, Jie Cao, Jiayin Lin, Jinchang Zhou, Fei Qin, Haohua Wang, Jianxiao Jiang, Lijun Deng, Yisi Zhan, Chaojun Xiao, Xusheng Dai, Xuan Yan, Nianyi Lin, Nan Zhang, Ruixin Ni, Yang Dang, Lei Hou, Yu Zhang, Xu Han, Manli Li, Juanzi Li, Zhiyuan Liu, Huiqin Liu, Maosong Sun. (2024). From MOOC to MAIC: Reshaping Online Teaching and Learning through LLM-driven Agents. Preprint. Under review. https://arxiv.org/abs/2409.03512 [doi:10.48550/arxiv.2409.03512](https://doi.org/10.48550/arxiv.2409.03512)

`q2 · i?` · `design · r2`

Annotation study of generated lecture scripts: each slide was rated by three independent annotators on a 5-point Likert scale across tone, clarity, supportiveness, and alignment. The article reports 'our approach (MAIC-FuncGen) achieves the highest overall score of 4.00' versus S2T (3.67), SCP (3.90), and Human (3.86). On tone, SCP (4.03) and the human scripts (4.02) scored slightly higher than MAIC-FuncGen (4.00). No significance test is reported, and learning was not measured.

> "As shown in Table 1, our approach (MAIC-FuncGen) achieves the highest overall score of 4.00, outperforming all baseline methods."

## Discussion


## Related Claims
- [Artifact-grounded agent responses are rated significantly higher than transcript-only responses on groundedness, analytical depth, helpfulness, relevance, and overall quality](artifact-grounded-responses-rated-higher.md) — related
- [PIVOT achieves the best automatic video-quality scores among the compared educational video generation methods on 40 STEM topics](pivot-best-automatic-video-quality-scores.md) — related
