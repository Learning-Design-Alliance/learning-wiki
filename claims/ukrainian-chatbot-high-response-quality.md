---
type: claim
title: The Ukrainian-T5-based chatbot achieved high automated and human-evaluated response quality in deployed use
description: The Ukrainian-T5-based chatbot achieved high automated and human-evaluated response quality in deployed use
id: ukrainian-chatbot-high-response-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: boiko-o-2025
    resource: "https://doi.org/10.70389/PJS.100201"
    title: "Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T. (2025). Interactive Learning of the Ukrainian Language Among Students Using AI-Based Chatbots: An Experimental Study. Premier Journal of Science. https://doi.org/10.70389/PJS.100201"
    author: Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: boiko-o-2025-2
    resource: "https://doi.org/10.70389/PJS.100201"
    title: "Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T. (2025). Interactive Learning of the Ukrainian Language Among Students Using AI-Based Chatbots: An Experimental Study. Premier Journal of Science. https://doi.org/10.70389/PJS.100201"
    author: Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: boiko-o-2025-3
    resource: "https://doi.org/10.70389/PJS.100201"
    title: "Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T. (2025). Interactive Learning of the Ukrainian Language Among Students Using AI-Based Chatbots: An Experimental Study. Premier Journal of Science. https://doi.org/10.70389/PJS.100201"
    author: Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T.
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# The Ukrainian-T5-based chatbot achieved high automated and human-evaluated response quality in deployed use

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · causal `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Automatic metrics showed high textual similarity to reference responses (BLEU 75%, ROUGE-L 82%, BERTScore 87%). [→ Boiko O 2025](#boiko-o-2025)
`q2 i?` Human linguistic experts rated responses highly for Correctness, Relevance and Pedagogical Helpfulness with substantial inter-rater agreement. [→ Boiko O 2025 (2)](#boiko-o-2025-2)
`q2 i?` Log analysis across deployed sessions showed 85.4% response accuracy with balanced query distribution across grammar, lexicon and communication. [→ Boiko O 2025 (3)](#boiko-o-2025-3)

## Evidence

### Boiko O 2025

Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T. (2025). Interactive Learning of the Ukrainian Language Among Students Using AI-Based Chatbots: An Experimental Study. Premier Journal of Science. https://doi.org/10.70389/PJS.100201

`q2 · i?` · `causal · r2`

Chatbot outputs were compared against 500 expert-crafted reference responses (inter-rater Cohen's Kappa 0.82); Table 2 reports BLEU 75% (SD 8), ROUGE-L 82% (SD 7), and BERTScore 87% (SD 6). These are descriptive quality metrics, not learning outcomes.

> "Automatic evaluation using BLEU, ROUGE-L, and BERTScore showed high textual similarity to reference responses."

### Boiko O 2025 (2)

Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T. (2025). Interactive Learning of the Ukrainian Language Among Students Using AI-Based Chatbots: An Experimental Study. Premier Journal of Science. https://doi.org/10.70389/PJS.100201

`q2 · i?` · `causal · r2`

Two linguistic experts independently rated a random sample of 100 chatbot responses on 5-point Likert scales for the three criteria; the printed Kappa values indicate substantial agreement.

> "Human evaluation by linguistic experts (Cohen's Kappa = 0.78–0.81) confirmed high scores for Correctness (4.3/5), Relevance (4.5/5), and Pedagogical Helpfulness (4.2/5), demonstrating both technical robustness and educational value."

### Boiko O 2025 (3)

Boiko O, Norik G, Vyshnevska G, Derevianko L and Gruba T. (2025). Interactive Learning of the Ukrainian Language Among Students Using AI-Based Chatbots: An Experimental Study. Premier Journal of Science. https://doi.org/10.70389/PJS.100201

`q2 · i?` · `causal · r2`

Analysis of chatbot log files (Table 1) also reported 7.8% system error frequency, 2.7 s mean bot response time, and 8.3 queries per 14.8-minute session. Accuracy was assessed by an internal classifier validated against 200 expert-labeled responses (F1 = 0.92).

> "The high response accuracy (85.4%) and balanced query distribution across grammar (38%), lexicon (35%), and communication (27%) skills further validate the system's pedagogical value."

## Discussion
Problems in the article itself, found on checking this page against it: Printed statistics conflict: Table 3's t(94) = 2.85 and 3.12 imply d of about 0.6, not 0.89 and 1.02; the total language score (85.2 ± 7.3 vs 68.5 ± 10.1) gives d of about 1.9, not 1.08; and control post-test means differ between Table 3 (3.8, 3.9) and the text (3.5, 3.8).

## Related Claims
- NLP metrics indicate the chatbot's response quality reached BLEU 75% and ROUGE-L 82% — possibly the same claim (merge candidate)
- Chatbot-supported students produced higher response relevance than control students — related
- [Cluster membership showed a strong multivariate effect on standard text-similarity metrics (Pillai's trace = 0.85, F(12, 248) = 15.31, p < 0.001)](manova-cluster-effect-text-metrics.md) — related
- [Automatic text-similarity metrics do not correlate with manual evaluation for Socratic utterance generation](automatic-metrics-uncorrelated-socratic-manual-eval.md) — reports the opposite
- [BLEU-4 scored zero on all 179 mathematical-proof responses, which the authors interpret as a property of n-gram metrics rather than system failure](bleu4-zero-mathematical-proofs-metric-limitation.md) — related
- [AlgoRAG answered all 179 TCS exam-style questions successfully with a mean response time of 38.0 seconds and a pedagogical quality score of 0.7620](algorag-100-success-179-tcs-questions.md) — related
- [Per-topic performance varied: NP-completeness scored highest ROUGE-1 F1 (0.1285), sorting algorithms highest pedagogical quality (0.8250), and recurrence relations lowest pedagogical quality (0.6629)](algorag-topic-specific-performance-variation.md) — related
- [Higher-bit quantisation (8-bit) better preserves structural coherence and semantic alignment in a Pidgin-fine-tuned LLM, achieving the highest ROUGE-L (0.3120) and BERTScore (0.8590) among the quantised models](higher-bit-quantisation-preserves-semantic-structure-pidgin-llm.md) — related
- [Generated content averaged BLEU 0.688, cultural relevance 4.4/5 and fluency 4.2/5 across tested African languages, with isiZulu highest and Amharic lowest](multilingual-quality-african-languages.md) — related
