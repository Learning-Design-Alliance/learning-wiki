---
type: claim
title: "Without chat history, LLMs gave more similar replies to messages that were more similar to each other; the association was generally weaker when the earlier chat was included"
description: "Without chat history, LLMs gave more similar replies to messages that were more similar to each other; the association was generally weaker when the earlier chat was included"
id: focal-message-similarity-predicts-reply-similarity-no-history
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

# Without chat history, LLMs gave more similar replies to messages that were more similar to each other; the association was generally weaker when the earlier chat was included

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In all four LLMs, the more similar two chat messages were, the more similar the replies to them when no chat history was given; with chat history the association was still positive but generally weaker. [→ Jiangang Hao 2026](#jiangang-hao-2026)

## Evidence

### Jiangang Hao 2026

Jiangang Hao (2026). Semantic Variability of LLM-Generated Replies Across LLMs: Implications for Designing Conversation-Based Assessment. Accepted to AI in Measurement and Education Conference – AIME 2026. https://doi.org/10.48550/arXiv.2608.24920

`q2 · i?` · `causal · r2`

Four LLMs (GPT-4o mini, GPT-5.4, GPT-5.4 mini, GPT-5.4 nano) each wrote 100 replies to each of 61 late-stage messages from two-person online problem-solving chats, once with and once without the earlier chat. Similarity is the cosine similarity of text embeddings. For each pair of messages, message similarity was plotted against reply similarity. The report shows this only as a figure and prints no correlation or significance test. The weakening with history was clearest for GPT-5.4 mini and GPT-5.4 nano.

> "Across all four LLMs, the no-history condition showed a clear positive relationship between the similarity of focal-messages and that of LLM-generated replies."

## Discussion


## Related Claims
- [Giving an LLM the earlier chat changed the content of its replies: replies with and without chat history to the same message were only moderately similar (median about 0.40 to 0.45)](chat-history-changes-reply-semantic-content.md) — related
- [Adding chat history made GPT-4o mini's repeated replies to the same message less consistent, and this drop was reliably smaller for GPT-5.4 and GPT-5.4 mini](history-effect-on-mean-similarity-varies-by-model.md) — related
- [LLM replies to messages from real problem-solving chats were not similar in meaning to what the human partner had actually replied, and adding chat history helped only slightly](llm-replies-low-alignment-with-human-replies.md) — related
- [Replies to the same message were much more alike within one LLM than between different LLMs, with or without chat history, so changing the model changes what a conversation-based assessment says](gpt54-family-lineage-response-consistency.md) — related
