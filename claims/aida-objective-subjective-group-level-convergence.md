---
type: claim
title: "AI-monitored attention and self-ratings did not line up consistently across three programs: steady attention went with self-rated gains in one, falling attention with no change in another, and the highest attention with no change in the third"
description: "AI-monitored attention and self-ratings did not line up consistently across three programs: steady attention went with self-rated gains in one, falling attention with no change in another, and the highest attention with no change in the third"
id: aida-objective-subjective-group-level-convergence
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: edquén-barboza-wa-2026
    title: Edquén Barboza WA 2026
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: edquén-barboza-wa-2026-2
    title: Edquén Barboza WA 2026 (2)
    q: 2
    i: "?"
    kind: causal
    rigour: 1
  - id: edquén-barboza-wa-2026-3
    title: Edquén Barboza WA 2026 (3)
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# AI-monitored attention and self-ratings did not line up consistently across three programs: steady attention went with self-rated gains in one, falling attention with no change in another, and the highest attention with no change in the third

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 3 causal `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person
> **Design limits** · Edquén Barboza WA 2026: groups were assigned but students were analysed as independent · Edquén Barboza WA 2026 (3): groups were assigned but students were analysed as independent (read from the study by two models, 2026-12-23)

## Subclaims
`q2 i?` Environmental Engineering's significant self-perception gains aligned with a consistent AI-monitored attention level of 53.7%. [→ Edquén Barboza WA 2026](#edquen-barboza-wa-2026)
`q2 i?` Civil Engineering's objective attention declined from 59% to 45% across sessions, which the article says provides a plausible explanation for the lack of subjective improvement. [→ Edquén Barboza WA 2026 (2)](#edquen-barboza-wa-2026-2)
`q2 i?` Systems Engineering maintained the highest average objective attention (55.0%) yet showed no perceived improvement, attributed to afternoon scheduling (14:05–16:50) and possible circadian fatigue. [→ Edquén Barboza WA 2026 (3)](#edquen-barboza-wa-2026-3)

## Evidence

### Edquén Barboza WA 2026

Edquén Barboza WA, Carlos Flores Ramirez R, Luna Villanueva JM, Ramirez Pezo YE, Lévano D and Casildo-Bedón NE (2026) Application of artificial intelligence to measure attention levels in university students. Front. Educ. 11:1753873. https://doi.org/10.3389/feduc.2026.1753873

`q2 · i?` · `causal · r1`

Group-level analysis across sessions (§4.5, Table 7) comparing objective AI attention to questionnaire perception in the Environmental Engineering group (3 analyzed sessions per Table 7); "Convergence: High AI reactivity aligns with significant self-perception gains".

> "Environmental Engineering students showed significant gains in self-perception (p < 0.05), aligning with a consistent AI-monitored attention level (53.7%)"

### Edquén Barboza WA 2026 (2)

Edquén Barboza WA, Carlos Flores Ramirez R, Luna Villanueva JM, Ramirez Pezo YE, Lévano D and Casildo-Bedón NE (2026) Application of artificial intelligence to measure attention levels in university students. Front. Educ. 11:1753873. https://doi.org/10.3389/feduc.2026.1753873

`q2 · i?` · `causal · r1`

Group-level session analysis (§4.5, Table 7) for Civil Engineering (3 analyzed sessions): "This objective decline provides a plausible explanation for the lack of significant improvement in their self-reported AIDA scores."

> "the Civil Engineering group exhibited a decreasing trend in objective attention (dropping from 59% in the first recorded session to 45% in the last)"

### Edquén Barboza WA 2026 (3)

Edquén Barboza WA, Carlos Flores Ramirez R, Luna Villanueva JM, Ramirez Pezo YE, Lévano D and Casildo-Bedón NE (2026) Application of artificial intelligence to measure attention levels in university students. Front. Educ. 11:1753873. https://doi.org/10.3389/feduc.2026.1753873

`q2 · i?` · `causal · r1`

Group-level analysis (§4.5, Table 7) for Systems Engineering (5 analyzed sessions): high objective attention with "Stable/No Signif. Change" subjective perception, attributed to afternoon scheduling.

> "although Systems Engineering maintained the highest average objective attention (55.0%), the lack of perceived improvement may be attributed to the specific time block (14:05–16:50), where circadian fatigue could mask the perception of dynamism despite high behavioral compliance"

## Discussion
Problems in the article itself, found on checking this page against it: The results text names Perceived Dynamism (D1) and Attentional Self-Assessment as the scales that changed, but Table 3 gives D1 p = 0.691 with D2 and D3 significant, and the discussion swaps the D2 and D3 labels. The abstract reports significant gains over the control group although the pooled comparison is null (p = 0.531). The sample is given as 160, 193, 89, 60 and 122 in different places.

## Learner Variables
- [Attention](../learner-variables/attention.md) — predictor: learners who differ on it differ in outcomes

## Related Claims
- [Environmental Engineering students' self-ratings changed on two of three attention-questionnaire scales after classes with AI attention monitoring, but the article's text and table disagree on which two](aida-environmental-wilcoxon-dim2-dim3-gains.md) — related
- [Self-rated attention scores differed between AI-monitored and control sections in Environmental Engineering only, on one of three scales](aida-mann-whitney-environmental-only-significant.md) — related
- [Civil and Systems Engineering students showed no significant changes on either intra-group or inter-group comparisons](aida-civil-systems-null-results.md) — possibly the same claim (merge candidate)
- [The MAKQ self-knowledge items show a stable two-factor structure: meta-attention control (15 items) and meta-attention monitoring (5 items)](makq-two-factor-self-knowledge-structure.md) — related
- [After data cleaning, global analyses showed no significant pre-post or group differences in any AIDA dimension](aida-global-analyses-no-significant-differences.md) — reports the opposite
