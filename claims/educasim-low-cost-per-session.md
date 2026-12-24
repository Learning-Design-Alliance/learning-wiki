---
type: claim
title: Simulated role play sessions cost $0.05-$0.10 each in the EducaSim deployment
description: Simulated role play sessions cost $0.05-$0.10 each in the EducaSim deployment
id: educasim-low-cost-per-session
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: cameron-mohne-2026
    resource: "https://doi.org/10.48550/arxiv.2603.11444"
    title: "Cameron Mohne, Nicholas Vo, Dora Demszky, Chris Piech. (2026). EducaSim: Interactive Simulacra for CS1 Instructional Practice. https://arxiv.org/abs/2603.11444 [doi:10.48550/arxiv.2603.11444](https://doi.org/10.48550/arxiv.2603.11444)"
    author: Cameron Mohne, Nicholas Vo, Dora Demszky, Chris Piech
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Simulated role play sessions cost $0.05-$0.10 each in the EducaSim deployment

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: local conditions change quickly

## Subclaims
`q2 i?` Using GPT 4.1-mini for text generation and Whisper-1 for transcription, per-session costs ranged from $0.05 to $0.10, with total hosting and API costs under $5 for 150 users. [→ Cameron Mohne 2026](#cameron-mohne-2026)

## Evidence

### Cameron Mohne 2026

Cameron Mohne, Nicholas Vo, Dora Demszky, Chris Piech. (2026). EducaSim: Interactive Simulacra for CS1 Instructional Practice. https://arxiv.org/abs/2603.11444 [doi:10.48550/arxiv.2603.11444](https://doi.org/10.48550/arxiv.2603.11444)

`q2 · i?` · `design · r2`

Cost accounting from the deployment's methodology section: the platform uses GPT 4.1-mini and Whisper-1, and "The cost-per-session currently can range from $0.05 - $0.10 depending on duration"; hosting and LLM API calls totaled less than $5 for 150 users at the time of writing.

> "EducaSim utilizes GPT 4.1-mini and Whisper-1 for text generation and audio transcription respectively. The cost-per-session currently can range from $0.05 - $0.10 depending on duration."

## Discussion
Problems in the article itself, found on checking this page against it: Section 2.4 prints $0.05-$0.10 a session and under $5 in total for 150 users, but Table 2 reports 254 sessions, which at $0.05 each would cost at least $12.70; the article does not reconcile the figures (the total may have been taken earlier).

## Related Claims
- [A deployment-hardening rehearsal with 50 distinct learner accounts recorded 50 completed sessions, 50 successful board pulls and 50 denials of student analytics access, with a median API session time of 3.064 s](hardening-rehearsal-50-sessions-and-access-denials.md) — related
- [Running the Socrates playground and grader incurred low cost, with even gpt-4o consuming only $169.90](socrates-low-operational-cost.md) — related
- [Video review sessions impose substantial time costs, with review sessions lasting roughly 30–90 minutes, and monetary costs are rarely reported](video-review-time-cost-sessions.md) — related
- [Running the AI role-play cost $USD 13.17 for a 20-minute activity with just over 20 students, corresponding to 408 API requests](ai-roleplay-token-cost-feasibility.md) — related
- [A hosting platform's built-in session-review feature rated every simulated cheater as honest, while rubric-based transcript review discriminated](platform-review-tools-rate-cheaters-honest.md) — related
