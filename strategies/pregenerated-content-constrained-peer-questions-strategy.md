---
type: strategy
id: pregenerated-content-constrained-peer-questions-strategy
title: Embed pre-generated, content-constrained AI peer questions into lecture flow as a lightweight alternative to fully interactive tutoring agents
description: "The article recommends pre-generating peer questions and scripting their delivery, with questions \"constrained not to introduce new factual information\", so both conditions receive the same instructor-provided explana..."
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
sources:
  - id: li-j-2026
    resource: "https://doi.org/10.3389/frvir.2026.1888063"
    title: "Li J, Caetano A, Höllerer T and Sra M (2026) Do virtual peer questions support learning in VR classrooms? An Exploratory Study. Front. Virtual Real. 7:1888063. https://doi.org/10.3389/frvir.2026.1888063"
    author: Li J, Caetano A, Höllerer T and Sra M
---

# Embed pre-generated, content-constrained AI peer questions into lecture flow as a lightweight alternative to fully interactive tutoring agents

> **Strategy** · [All strategies](index.md)
> **Evidence** · 6 claims (4 for, 2 mixed) · 2 studies (2 causal), `q2` · 1 of 2 report an effect size · 1 claim rests on one study

## Description
The article recommends pre-generating peer questions and scripting their delivery, with questions "constrained not to introduce new factual information", so both conditions receive the same instructor-provided explanations while only the active experience adds questions and turn-taking. This "removed variation due to real-time generation" and provided "a lightweight design alternative to fully interactive tutoring agents". In deployment, the authors state the no-new-information constraint "can be enforced automatically, for example, via retrieval-grounded generation (RAG) or an LLM-as-judge filter".

## Design Implications

### Context
#### Requirements
- All instructor and peer dialogue is pre-generated and synthesized in advance to maintain consistent content, timing, and delivery
- Questions must reference only material from the slide, introducing no new factual information
#### Constraints
- Pre-generation strengthens experimental control at the cost of spontaneity and adaptivity
- The peer agents only asked clarifying questions, while real students would engage in a broader range of behaviors including elaboration, critique, and discussion

### Target Learners
- University students in asynchronous or VR-supported lecture courses

### Target Learning Goals
- Quiz performance on retention and transfer items
- Engagement and focus during lecture

### Affordances
- [Peer Questioning Social Vicarious Metacognitive Framing](../theories/social-learning-theory.md)

## Claims

- [Learners in a VR lecture where virtual peers asked pre-generated questions scored higher on an immediate quiz than learners in a passive VR lecture with the same instructor explanations](../claims/vr-peer-questioning-quiz-performance.md) [+M]
- [Learners in the peer-questioning VR condition reported higher engagement and perceived the presence of other students as making the classroom feel more realistic](../claims/vr-peer-questioning-engagement-realism.md) [+M]
- [The peer-questioning condition reported stronger socially supported focus and rated instructor delivery as clearer despite identical instructor explanations](../claims/vr-peer-questioning-focus-clarity.md) [+M]
- [Preference for lectures in this VR format was higher in the peer-questioning condition, while the difference in perceived new learning did not reach significance](../claims/vr-peer-questioning-preference-learned-null.md) [+M]
- [Participants in the peer-questioning condition reported lower awareness of their real-world surroundings, while other presence measures did not differ significantly](../claims/vr-peer-questioning-presence-real-world-awareness.md) [~M]
- [Pacing, enjoyment, comprehension relative to traditional video, recommendation, intuition reliance, and simulator sickness did not differ significantly between conditions](../claims/vr-peer-questioning-secondary-null-outcomes.md) [~M]

## Related Strategies
- 

## Examples
-

## Key Sources
- Li J, Caetano A, Höllerer T and Sra M (2026) Do virtual peer questions support learning in VR classrooms? An Exploratory Study. Front. Virtual Real. 7:1888063. https://doi.org/10.3389/frvir.2026.1888063
