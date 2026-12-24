---
type: claim
title: "Adding chat history made GPT-4o mini's repeated replies to the same message less consistent, and this drop was reliably smaller for GPT-5.4 and GPT-5.4 mini"
description: "Adding chat history made GPT-4o mini's repeated replies to the same message less consistent, and this drop was reliably smaller for GPT-5.4 and GPT-5.4 mini"
id: history-effect-on-mean-similarity-varies-by-model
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

# Adding chat history made GPT-4o mini's repeated replies to the same message less consistent, and this drop was reliably smaller for GPT-5.4 and GPT-5.4 mini

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Chat history lowered the average similarity among GPT-4o mini's replies to the same message (-0.0415, p = 0.006) and raised their spread (0.0162, p = 0.011); the drop in average similarity was offset for GPT-5.4 (interaction 0.0534, p = 0.012) and GPT-5.4 mini (0.0505, p = 0.017), with no reliable difference detected for GPT-5.4 nano (0.0273, p = 0.196). [→ Jiangang Hao 2026](#jiangang-hao-2026)

## Evidence

### Jiangang Hao 2026

Jiangang Hao (2026). Semantic Variability of LLM-Generated Replies Across LLMs: Implications for Designing Conversation-Based Assessment. Accepted to AI in Measurement and Education Conference – AIME 2026. https://doi.org/10.48550/arXiv.2608.24920

`q2 · i?` · `causal · r2`

Four LLMs (GPT-4o mini, GPT-5.4, GPT-5.4 mini, GPT-5.4 nano) each wrote 100 replies to each of 61 late-stage messages from two-person online problem-solving chats, once with and once without the earlier chat. Similarity is the cosine similarity of text embeddings. Linear mixed-effects models (N = 488; 61 messages) tested model, history and their interaction, adjusting for similarity to the human reply. Without history, the spread of similarities was larger for GPT-5.4 than for GPT-4o mini (0.0202, p = 0.002) and smaller for GPT-5.4 nano (-0.0372, p < .001). The changes are small on a similarity scale whose GPT-4o mini baseline is about 0.73. Temperature was fixed at 0.7 for GPT-4o mini only.

> "For the Similarity Mean Model, the with-history condition was associated with lower mean pairwise similarity for the reference model, GPT-4o mini. However, the interaction terms for GPT-5.4 and GPT-5.4 mini were positive and statistically significant."

## Discussion


## Related Claims
- [Giving an LLM the earlier chat changed the content of its replies: replies with and without chat history to the same message were only moderately similar (median about 0.40 to 0.45)](chat-history-changes-reply-semantic-content.md) — related
- [Without chat history, LLMs gave more similar replies to messages that were more similar to each other; the association was generally weaker when the earlier chat was included](focal-message-similarity-predicts-reply-similarity-no-history.md) — related
- [Replies to the same message were much more alike within one LLM than between different LLMs, with or without chat history, so changing the model changes what a conversation-based assessment says](gpt54-family-lineage-response-consistency.md) — related
- [LLM replies to messages from real problem-solving chats were not similar in meaning to what the human partner had actually replied, and adding chat history helped only slightly](llm-replies-low-alignment-with-human-replies.md) — related
