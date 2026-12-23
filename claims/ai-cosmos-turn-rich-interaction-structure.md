---
type: claim
title: AI Cosmos produces a turn-rich, more iterative interaction pattern at equal total input volume
description: AI Cosmos produces a turn-rich, more iterative interaction pattern at equal total input volume
id: ai-cosmos-turn-rich-interaction-structure
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: ai-cosmos-team-2026
    resource: "https://arxiv.org/abs/2610.40031"
    title: "AI Cosmos Team. (2026). AI Cosmos: An Agentic Infra for Situated Learning. arXiv. https://arxiv.org/abs/2610.40031"
    author: AI Cosmos Team
    q: 3
    i: 3
    kind: causal
    rigour: "?"
  - id: ai-cosmos-team-2026-2
    resource: "https://arxiv.org/abs/2610.40031"
    title: "AI Cosmos Team. (2026). AI Cosmos: An Agentic Infra for Situated Learning. arXiv. https://arxiv.org/abs/2610.40031"
    author: AI Cosmos Team
    q: 3
    i: "?"
    kind: causal
    rigour: "?"
---

# AI Cosmos produces a turn-rich, more iterative interaction pattern at equal total input volume

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r?` · `q3` · `i3` large
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i3` AI Cosmos elicited approximately 1.7x as many dialogue turns as either control (eta squared = 0.288) while total student input did not differ, with students producing about 40% fewer characters per turn. [→ AI Cosmos Team 2026](#ai-cosmos-team-2026)
`q3 i?` Raw interaction volume was only weakly associated with learning gain, suggesting the learning advantage is not explained by greater interaction volume. [→ AI Cosmos Team 2026 (2)](#ai-cosmos-team-2026-2)

## Evidence

### AI Cosmos Team 2026

AI Cosmos Team. (2026). AI Cosmos: An Agentic Infra for Situated Learning. arXiv. https://arxiv.org/abs/2610.40031

`q3 · i3` · `causal · r?`

Interaction-structure analysis of the bar-exam RCT logs: total input volume (median about 7,100 Chinese characters) and session counts did not differ (p = 0.88; p = 0.71), but turn counts differed strongly, with eta squared = 0.288 and Hedges g = 1.23. Characters per turn fell about 40% (162 vs. 259/276; g = -0.80).

> "AI Cosmos elicited approximately 1.7×as many dialogue turns as either control (51.0± 21.1 vs. 29.6± 13.2 and 29.2± 13.2; 𝐹(2, 108)= 21.8, 𝑝 = 1.1× 10−8, 𝜂2 = 0.288; both pairwise 𝑝 < 10−5; 𝑔 = 1.23[0.79, 1.76])."

### AI Cosmos Team 2026 (2)

AI Cosmos Team. (2026). AI Cosmos: An Agentic Infra for Situated Learning. arXiv. https://arxiv.org/abs/2610.40031

`q3 · i?` · `causal · r?`

Correlational analysis of the same trial: the article prints rounds r = 0.16, p = 0.09 and characters r = 0.07, n.s.; the turn-gain association attenuated after controlling for condition (r = 0.06, n.s.), so the advantage is attributed to how participation was structured, not volume.

> "Raw interaction volume itself was only weakly associated with learning gain (rounds: 𝑟 = 0.16, 𝑝= 0.09; characters: 𝑟 = 0.07, n.s.), and the association between dialogue turns and gain was further attenuated after controlling for condition (𝑟 = 0.06, n.s.)."

## Discussion


## Related Claims
- [Voice modality roughly doubled dialogue turns and question-asking on equal engaged time within the same students](voice-doubles-turns-and-questions-equal-engaged-time.md) — related
- [Human-human L2 dialogue has more and shorter turns while AI dialogue has fewer, longer turns with more words per turn](ai-dialogue-fewer-longer-turns-l2.md) — reports the opposite
- [Despite longer AI-led sessions, the proportion of student-generated dialogue was markedly and significantly lower with the AI than with the teacher in both grades](ai-conversational-dominance-lower-student-contribution.md) — related
- [Curiosity-modulated tutoring produces roughly 2.4× more conversational turns than baseline under fixed time budgets](curiosity-modulation-increases-conversational-turns.md) — related
- [Learners show stronger short-term syntactic priming with the AI partner, significant across all three recency-window operationalizations including one equalizing input volume](ai-syntactic-priming-advantage-survives-controls.md) — related
