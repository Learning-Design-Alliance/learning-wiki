---
type: claim
title: GenAI tools reliably fail to identify and correct math misconceptions, though a fine-tuned advanced model succeeded
description: GenAI tools reliably fail to identify and correct math misconceptions, though a fine-tuned advanced model succeeded
id: genai-fails-math-misconception-identification
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-01
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: fulsher-et-al-2026
    resource: "https://doi.org/10.1007/s00146-025-02536-y"
    title: "Ali Fulsher, Marianna Pagkratidou, Panayiota Kendeou. (2026). GenAI and misinformation in education: a systematic scoping review of opportunities and challenges. AI & SOCIETY. https://doi.org/10.1007/s00146-025-02536-y"
    author: Ali Fulsher, Marianna Pagkratidou, Panayiota Kendeou
    q: 2
    i: "?"
    kind: review
    rigour: 3
  - id: fulsher-et-al-2026-2
    resource: "https://doi.org/10.1007/s00146-025-02536-y"
    title: "Ali Fulsher, Marianna Pagkratidou, Panayiota Kendeou. (2026). GenAI and misinformation in education: a systematic scoping review of opportunities and challenges. AI & SOCIETY. https://doi.org/10.1007/s00146-025-02536-y"
    author: Ali Fulsher, Marianna Pagkratidou, Panayiota Kendeou
    q: 2
    i: "?"
    kind: review
    rigour: 3
---

# GenAI tools reliably fail to identify and correct math misconceptions, though a fine-tuned advanced model succeeded

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · review `r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across reviewed studies, GenAI tools performed poorly at identifying and correcting math misconceptions, even after fine-tuning and prompt engineering, while handling English and science misconceptions with greater ease. [→ Fulsher et al. 2026](#fulsher-et-al-2026)
`q2 i?` Only a more advanced model with highly curated fine-tuning successfully identified and corrected students' math misconceptions. [→ Fulsher et al. 2026 (2)](#fulsher-et-al-2026-2)

## Evidence

### Fulsher et al. 2026

Ali Fulsher, Marianna Pagkratidou, Panayiota Kendeou. (2026). GenAI and misinformation in education: a systematic scoping review of opportunities and challenges. AI & SOCIETY. https://doi.org/10.1007/s00146-025-02536-y

`q2 · i?` · `review · r3`

The review reports, citing Scarlatos et al. and Smart et al., that comparisons of multiple GenAI tools (e.g., GPT-3.5/4, Llama-2, Gemini-pro) found "none were able to accurately identify math misconceptions" nor consistently give corrective feedback, even after fine-tuning and prompt engineering.

> "Scarlatos et al. (2024) and Smart et al. (2024) compared multiple GenAI tools, finding that none were able to accurately identify math misconceptions nor consistently provide appropriate, corrective feedback—even after fine-tuning and prompt engineering."

### Fulsher et al. 2026 (2)

Ali Fulsher, Marianna Pagkratidou, Panayiota Kendeou. (2026). GenAI and misinformation in education: a systematic scoping review of opportunities and challenges. AI & SOCIETY. https://doi.org/10.1007/s00146-025-02536-y

`q2 · i?` · `review · r3`

The review reports, citing Ross and Andreas (2024), that success at identifying and correcting students' math misconceptions occurred "only when using a more advanced model with highly curated fine-tuning" (the researcher-fine-tuned ATOM model with ChatGPT 4).

> "Only when using a more advanced model with highly curated fine-tuning did GenAI successfully identify and correct students' math misconceptions (Ross and Andreas 2024)."

## Discussion


## Related Claims
- [Frontier LLMs achieve the best balance between detecting misconceptions in correct-answer cases and not over-flagging correct students, while fine-tuned local models achieve under 58% TM recall](frontier-llms-best-balance-tm-detection.md) — reports the opposite
- [Supervised fine-tuning on misconception-faithful demonstrations sharply improves SFS (up to +0.555 on Malrule for Qwen3-4B)](sft-improves-selective-update-behavior.md) — reports the opposite
- [Instruction-tuning a student model on a single misconception overgeneralizes the error across problems and degrades correct-solving accuracy](student-model-misconception-overgeneralization-degrades-accuracy.md) — related
- [Fine-tuned Flan-T5 models perform very poorly on held-out Socratic debugging dialogues](flan-t5-finetuning-poor-socratic-debugging.md) — related
