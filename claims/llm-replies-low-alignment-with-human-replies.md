---
type: claim
title: "LLM replies to messages from real problem-solving chats were not similar in meaning to what the human partner had actually replied, and adding chat history helped only slightly"
description: "LLM replies to messages from real problem-solving chats were not similar in meaning to what the human partner had actually replied, and adding chat history helped only slightly"
id: llm-replies-low-alignment-with-human-replies
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: jiangang-hao-2026
    resource: "https://doi.org/10.48550/arXiv.2608.24920"
    title: "Jiangang Hao (2026). Semantic Variability of LLM-Generated Replies Across LLMs: Implications for Designing Conversation-Based Assessment. Accepted to AI in Measurement and Education Conference – AIME 2026. https://doi.org/10.48550/arXiv.2608.24920"
    author: Jiangang Hao
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# LLM replies to messages from real problem-solving chats were not similar in meaning to what the human partner had actually replied, and adding chat history helped only slightly

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across four LLMs, replies to 61 chat messages had low semantic similarity to the human teammate's actual reply, with a slight improvement when the earlier chat was included. [→ Jiangang Hao 2026](#jiangang-hao-2026)

## Evidence

### Jiangang Hao 2026

Jiangang Hao (2026). Semantic Variability of LLM-Generated Replies Across LLMs: Implications for Designing Conversation-Based Assessment. Accepted to AI in Measurement and Education Conference – AIME 2026. https://doi.org/10.48550/arXiv.2608.24920

`q2 · i?` · `causal · r2`

Four LLMs (GPT-4o mini, GPT-5.4, GPT-5.4 mini, GPT-5.4 nano) each wrote 100 replies to each of 61 late-stage messages from two-person online problem-solving chats, once with and once without the earlier chat. Similarity is the cosine similarity of text embeddings. Each reply was compared with the one the human partner had sent, for messages where that reply had been coded highly relevant. The report shows the result in a figure and prints no values or test. The chats came from Amazon Mechanical Turk workers in 2018, and low similarity to one human reply does not mean an LLM reply was unsuitable.

> "The LLM-generated replies are consistently not similar with human replies, though including chat history can slightly improve the situation."

## Discussion


## Related Claims
- [Adding chat history made GPT-4o mini's repeated replies to the same message less consistent, and this drop was reliably smaller for GPT-5.4 and GPT-5.4 mini](history-effect-on-mean-similarity-varies-by-model.md) — related
- [Without chat history, LLMs gave more similar replies to messages that were more similar to each other; the association was generally weaker when the earlier chat was included](focal-message-similarity-predicts-reply-similarity-no-history.md) — related
- [Giving an LLM the earlier chat changed the content of its replies: replies with and without chat history to the same message were only moderately similar (median about 0.40 to 0.45)](chat-history-changes-reply-semantic-content.md) — related
- [Human-LLM agreement remains low across constructs (κ = 0.000 to 0.419), with self-efficacy showing the best alignment and Prior KSAs none](human-llm-agreement-low-construct-varying.md) — related
- [Sentiment scores of LLM-generated replies differ significantly from human replies under both classifiers](llm-vs-human-sentiment-significant-difference.md) — related
