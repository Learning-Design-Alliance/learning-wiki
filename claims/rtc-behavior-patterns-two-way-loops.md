---
type: claim
title: "When 13 adults programmed together in a real-time shared editor, their logs showed revision and annotation patterns that were absent when they programmed alone"
description: "When 13 adults programmed together in a real-time shared editor, their logs showed revision and annotation patterns that were absent when they programmed alone"
id: rtc-behavior-patterns-two-way-loops
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-18
evidence_strength: moderate
newest_evidence: 2021
sources:
  - id: ting-chia-hsu-2021
    resource: "https://doi.org/10.1007/s11412-021-09357-3"
    title: "Ting-Chia Hsu, Hal Abelson, Evan Patton, Shih-Chu Chen, Hsuan-Ning Chang. (2021). Self-efficacy and behavior patterns of learners using a real-time collaboration system developed for group programming. International Journal of Computer-Supported Collaborative Learning. https://doi.org/10.1007/s11412-021-09357-3"
    author: Ting-Chia Hsu, Hal Abelson, Evan Patton, Shih-Chu Chen, Hsuan-Ning Chang
    q: 1
    i: "?"
    kind: causal
    rigour: 1
---

# When 13 adults programmed together in a real-time shared editor, their logs showed revision and annotation patterns that were absent when they programmed alone

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r1` · `q2`
> **Currency** · newest study 2021 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q1 i?` Logs of multi-user programming with the real-time collaboration (RTC) tool showed significant sequences absent from individual programming: moving back and forth between selecting or moving blocks and adding conditional blocks, deleting or revising a component and then adding one, and writing an annotation and then adding a component. [→ Ting-Chia Hsu 2021](#ting-chia-hsu-2021)
`q1 i?` The researchers often observed partners working on different tasks at the same time, such as one user arranging interface components while another dragged blocks. [→ Ting-Chia Hsu 2021](#ting-chia-hsu-2021)

## Evidence

### Ting-Chia Hsu 2021

Ting-Chia Hsu, Hal Abelson, Evan Patton, Shih-Chu Chen, Hsuan-Ning Chang. (2021). Self-efficacy and behavior patterns of learners using a real-time collaboration system developed for group programming. International Journal of Computer-Supported Collaborative Learning. https://doi.org/10.1007/s11412-021-09357-3

`q1 · i?` · `causal · r1`

Behavior sequence analysis of system logs from 13 cases using GSEQ 5.1, with 1,897 individual-programming and 3,571 RTC behavior codes (everyone worked alone first and then in groups), z-scores above 1.96 marking significance. A total of "1,897 behavior codes for individual programming were recorded in the logs, as were a total of 3,571 behavior codes for multi-user programming".

> "In Fig. 4, RTC achieved the two-way loop, BMOΔBCC, while individual programming only from BMO to BCC. There were more conditions and revisions taken into consideration during multi-user programming on the RTC. In addition, the action of interface design during multi-user programming on the RTC resulted in the significant behavior pattern, DEL◊DCR"

## Discussion
Problems in the article itself, found on checking this page against it: The text and Fig. 4 say individual programming ran only from selecting/moving a block (BMO) to adding a conditional block (BCC), but Table 5 shows the reverse (BCC to BMO z = 8.32; BMO to BCC z = -3.47). The two-way loop in group work is supported by Table 6.

## Related Claims

- [Overall CPSE did not differ significantly between individual programming and RTC-based collaborative programming](cpse-similar-individual-and-collaborative-programming.md)
- [Different group compositions adopted different collaboration strategies: homogeneous groups split interface and programming work, while the heterogeneous CS/non-CS pair showed the most divergent behavior patterns](grouping-type-different-collaboration-strategies.md) — related
