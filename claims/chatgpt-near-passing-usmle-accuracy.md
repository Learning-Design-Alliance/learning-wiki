---
type: claim
title: ChatGPT achieved accuracy at or near the USMLE passing threshold across Steps 1, 2CK, and 3 in open-ended and multiple-choice prompt formats without specialized training
description: ChatGPT achieved accuracy at or near the USMLE passing threshold across Steps 1, 2CK, and 3 in open-ended and multiple-choice prompt formats without specialized training
id: chatgpt-near-passing-usmle-accuracy
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2023
recheck_by: 2026
sources:
  - id: kung-th-2023
    title: Kung TH 2023
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: kung-th-2023-2
    title: Kung TH 2023 (2)
    q: 2
    i: "?"
    kind: causal
    rigour: 1
---

# ChatGPT achieved accuracy at or near the USMLE passing threshold across Steps 1, 2CK, and 3 in open-ended and multiple-choice prompt formats without specialized training

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r1`, 1 design `r2` · `q2`
> **Currency** · newest study 2023 · not yet checked against its sources · not reviewed by a person · recheck by 2026: tool and model accuracy changes quickly
> **Design limits** · Kung TH 2023 (2): no comparison group (read from the study by two models, 2026-12-13)

## Subclaims
`q2 i?` ChatGPT accuracy on USMLE Steps 1, 2CK, and 3 ranged from about 52% to 75% depending on exam and prompt format, approaching the approximately 60% pass threshold. [→ Kung TH 2023](#kung-th-2023)
`q2 i?` In the forced-justification multiple-choice format, accuracy was 64.5%/52.4%/65.2% (censored) for Steps 1, 2CK, and 3. [→ Kung TH 2023 (2)](#kung-th-2023-2)

## Evidence

### Kung TH 2023

Kung TH, Cheatham M, Medenilla A, Sillos C, De Leon L, Elepaño C, et al. (2023) Performance of ChatGPT on USMLE: Potential for AI-assisted medical education using large language models. PLOS Digit Health 2(2): e0000198. https://doi.org/10.1371/journal.pdig.0000198

`q2 · i?` · `design · r2`

Evaluation of ChatGPT on 350 filtered USMLE-2022 sample items encoded as open-ended questions, with outputs adjudicated by blinded physicians. Censored accuracy was 75.0% (Step 1), 61.5% (Step 2CK), and 68.8% (Step 3), "respectively (Fig 2A)".

> "With indeterminate responses censored/included, ChatGPT accuracy for USMLE Steps 1, 2CK, and 3 was 75.0%/45.4%, 61.5%/54.1%, and 68.8%/61.5%, respectively (Fig 2A)."

### Kung TH 2023 (2)

Kung TH, Cheatham M, Medenilla A, Sillos C, De Leon L, Elepaño C, et al. (2023) Performance of ChatGPT on USMLE: Potential for AI-assisted medical education using large language models. PLOS Digit Health 2(2): e0000198. https://doi.org/10.1371/journal.pdig.0000198

`q2 · i?` · `causal · r1`

Same evaluation with items encoded as multiple choice single answer with forced justification (MC-J), simulating insight-seeking user behavior. Censored accuracy was 64.5%, 52.4%, and 65.2% across the three steps, "respectively (Fig 2B)".

> "With indeterminate responses censored/included, ChatGPT accuracy was 64.5%/ 41.2%, 52.4%/49.5%, and 65.2%/59.8%, respectively (Fig 2B)."

## Discussion


## Related Claims
- [ChatGPT explanations contained at least one significant insight in 88.9% of responses, with a paradoxical insight decrease for Step 2CK under forced justification](chatgpt-explanations-significant-insight-prevalence.md) — related
- [GPT-4 achieves passing accuracy on USMLE Steps 1–3 (mean 86%), significantly exceeding GPT-3.5 (mean 56%)](gpt4-usme-passing-accuracy-exceeds-gpt35.md) — related
- [ChatGPT performed at or near the passing threshold on the United States Medical Licensing Exam without domain fine-tuning (reported from Kung et al.)](chatgpt-near-passing-threshold-usmle.md) — possibly the same claim (merge candidate)
- [Newer OpenAI LLM versions achieve significantly higher pooled accuracy on biomedical MCQs than earlier versions (GPT‐4o–o1: 90%; GPT‐4: 82%; GPT‐3/3.5: 59%)](openai-llm-accuracy-improves-across-versions-biomedical-mcq.md) — related
