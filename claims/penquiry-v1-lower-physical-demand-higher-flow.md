---
type: claim
title: In Study 1, Penquiry V1 reduced physical demand and better maintained learning flow, and received higher TAM ratings, than a keyboard baseline
description: In Study 1, Penquiry V1 reduced physical demand and better maintained learning flow, and received higher TAM ratings, than a keyboard baseline
id: penquiry-v1-lower-physical-demand-higher-flow
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
sources:
  - id: tlx-physical
    resource: "https://doi.org/10.48550/arxiv.2609.19870"
    title: tlx-physical
    q: 3
    i: "?"
    kind: causal
    rigour: 1
  - id: tlx-flow
    title: tlx-flow
    q: 3
    i: "?"
    kind: design
    rigour: 3
  - id: tam-1
    title: tam-1
    q: 3
    i: "?"
    kind: design
    rigour: 3
---

# In Study 1, Penquiry V1 reduced physical demand and better maintained learning flow, and received higher TAM ratings, than a keyboard baseline

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 2 design `r3`, 1 causal `r1` · `q3`
> **Currency** · no dated study recorded · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` V1 imposed significantly lower physical demand than the baseline (4.06 vs. 2.31, p<0.001). [→ tlx-physical](#tlx-physical)
`q3 i?` V1 showed a statistically significant advantage in Maintained Learning Flow (4.06 vs. 5.63, p=0.046). [→ tlx-flow](#tlx-flow)
`q3 i?` V1 received significantly higher TAM ratings than the baseline in most categories including perceived usefulness and intention to use. [→ tam-1](#tam-1)

## Evidence

### tlx-physical

Jeongmin Rhee, Changhee Lee, Hyunwoo Kim, Kiroong Choe, Bohyoung Kim, Sungahn Ko, and Jinwook Seo. 2026. Penquiry: A Pen-based Interactive In-situ Q&A System Leveraging LLMs. https://arxiv.org/abs/2609.19870 [doi:10.48550/arxiv.2609.19870](https://doi.org/10.48550/arxiv.2609.19870)

`q3 · i?` · `causal · r1`

Within-subjects Study 1 (N=16) comparing Penquiry V1 against a keyboard baseline on a NASA-TLX administered on 7-point scales; the printed Physical Demand row shows baseline 4.06 versus V1 2.31 with p<0.001. No standardized effect size is printed.

> "2. Physical Demand 4.06 2.31 <0.001***"

### tlx-flow

Jeongmin Rhee, Changhee Lee, Hyunwoo Kim, Kiroong Choe, Bohyoung Kim, Sungahn Ko, and Jinwook Seo. 2026. Penquiry: A Pen-based Interactive In-situ Q&A System Leveraging LLMs. https://arxiv.org/abs/2609.19870

`q3 · i?` · `design · r3`

Same within-subjects Study 1 NASA-TLX results: the printed Maintained Learning Flow row shows baseline 4.06 versus Penquiry V1 5.63, p=0.046. The article reports this as a statistically significant advantage without an effect size.

> "5. Maintained Learning Flow 4.06 5.63 0.046*"

### tam-1

Jeongmin Rhee, Changhee Lee, Hyunwoo Kim, Kiroong Choe, Bohyoung Kim, Sungahn Ko, and Jinwook Seo. 2026. Penquiry: A Pen-based Interactive In-situ Q&A System Leveraging LLMs. https://arxiv.org/abs/2609.19870

`q3 · i?` · `design · r3`

Study 1 TAM questionnaire (N=16, within-subjects): V1 rated higher on usefulness (5.98 vs. 6.63, p=0.029) and intention to continue use (5.44 vs. 6.31, p=0.008); intuitiveness was n.s. Average SUS for V1 was 80.78, rated "Excellent".

> "The evaluation of TAM showed thatPenquiryV1 received significantly higher ratings than the baseline condition in most categories, including perceived usefulness and intention to use (Table 1)."

## Discussion


## Related Claims
- [Pen input supported deictic referencing: 85% of V1 queries contained at least one visible pen mark, and ease of referencing improved significantly over the baseline](pen-marks-deictic-referencing-study1.md) — related
- [In Study 1, learners preferred Penquiry V1 for part-scoped, specific-target and short questions, and favored the baseline for general topics and longer interpretive questions](penquiry-v1-question-type-preferences.md) — related
- [In the TAM structural model, satisfaction mediated sustained use: usability strongly predicted usefulness (β = 0.93), usefulness predicted satisfaction (β = 0.76), but usefulness did not directly predict use intention (β = 0.02, p = .896)](satisfaction-mediates-agent-use.md) — related
- [Unmediated pen input introduced new pen-specific barriers: lack of visual feedback on referential intent and high interaction cost of handwriting complex queries](pen-specific-barriers-unmediated-ink.md) — related
- [Both conditions significantly preferred the 3D-printed haptic burette interface over the keyboard](device-preference-3d-printed-burette.md) — related
