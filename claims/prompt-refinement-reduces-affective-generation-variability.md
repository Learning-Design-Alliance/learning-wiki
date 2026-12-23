---
type: claim
title: Prompt refinement reduced affective-generation variability, with mean generation standard deviation falling from 0.307 to 0.238 on held-out dialogues
description: Prompt refinement reduced affective-generation variability, with mean generation standard deviation falling from 0.307 to 0.238 on held-out dialogues
id: prompt-refinement-reduces-affective-generation-variability
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: josh-dean-karan-patel-gaurangi-raul-yu-zheng-lin-jesus-pacheco-sicong-shao-shalaka-satam-soheil-salehi-pratik-satam-2026
    resource: "https://arxiv.org/abs/2611.28293"
    title: "Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293"
    author: Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Prompt refinement reduced affective-generation variability, with mean generation standard deviation falling from 0.307 to 0.238 on held-out dialogues

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across repeated stochastic decoding runs on 100 held-out conversations, the optimized prompt lowered average generation standard deviation relative to the baseline prompt. [→ Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026](#josh-dean-karan-patel-gaurangi-raul-yu-zheng-lin-jesus-pacheco-sicong-shao-shalaka-satam-soheil-salehi-pratik-satam-2026)

## Evidence

### Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam 2026

Josh Dean; Karan Patel; Gaurangi Raul; Yu-Zheng Lin; Jesus Pacheco; Sicong Shao; Shalaka Satam; Soheil Salehi; Pratik Satam (2026). Feedback-Driven Prompt Refinement for Educational AI: Affective Trajectory Estimation and Bloom's Taxonomy Classification. IEEE Transactions on Education (preprint). https://arxiv.org/abs/2611.28293

`q2 · i?` · `design · r2`

Held-out numerical evaluation of the same 100-dialogue affective task, averaging the executor's standard deviation across repeated generations. The optimized prompt produced a "22.48% reduction in output variability" (0.307 to 0.238). The article reports no confidence interval for this improvement.

> "the average standard deviation (σ) across independent stochastic decoding runs decreased from 0.307 to 0.238, representing a 22.48% reduction in output variability"

## Discussion


## Related Claims
- Case analyses of two EduTalk dialogues descriptively illustrate affective trajectory patterns and run-to-run variability under the refined procedure — related
- [Refined prompts raised multi-label Bloom's Taxonomy micro-F1 from 0.687 to 0.893 on 1,000 held-out learning outcomes](prompt-refinement-raises-bloom-micro-f1.md) — related
- [Feedback-driven prompt refinement reduced affective mean absolute error against a model-generated reference from 0.742 to 0.702 on 100 held-out EduTalk dialogues](prompt-refinement-reduces-affective-trajectory-mae.md) — related
- [GPT-2 generates different text for the same prompt across repeated runs, demonstrating its stochastic output](gpt2-stochastic-output-varies-across-runs.md) — related
- [The benchmark procedure is stable under stochastic decoding, with a maximum accuracy standard deviation of 0.43% over 20 repeated runs](cdpk-benchmark-stability-0-43-percent-sd.md) — related
- [Smaller local LLMs show a minor position bias toward option ordering and partially guessing-like error variation, but accuracy remains relatively stable across permutations and repeated sampling runs](minor-position-bias-and-partial-guessing-in-small-llms.md) — related
- [Re-sampling the same question against a fixed interaction history produces diverging LLM answers, revealing stochastic flips and trajectory bifurcation](llm-resampling-reveals-stochastic-flips.md) — related
