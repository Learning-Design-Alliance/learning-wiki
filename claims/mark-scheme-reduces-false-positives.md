---
type: claim
title: "Giving a language model the mark scheme cut false alarms against students with correct reasoning from 25.4% to 18.0% but did not help it find hidden misconceptions"
description: "Giving a language model the mark scheme cut false alarms against students with correct reasoning from 25.4% to 18.0% but did not help it find hidden misconceptions"
id: mark-scheme-reduces-false-positives
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: moiz-imran-2026
    resource: "https://doi.org/10.48550/arXiv.2606.23205"
    title: "Imran, M., & Bulathwela, S. (2026). The Correct Answer Trap: Pedagogically-Grounded Detection and Feedback for Hidden Misconceptions. PEAF 2026: Workshop on Pedagogical Evaluation of Automated Feedback. https://doi.org/10.48550/arXiv.2606.23205"
    author: "Imran, M., & Bulathwela, S."
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# Giving a language model the mark scheme cut false alarms against students with correct reasoning from 25.4% to 18.0% but did not help it find hidden misconceptions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Removing the mark scheme from Gemma 4's prompt leaves detection of hidden misconceptions unchanged but raises the false positive rate for students with correct answers and correct reasoning from 18.0% to 25.4% (p < 0.001). [→ Moiz Imran 2026](#moiz-imran-2026)

## Evidence

### Moiz Imran 2026

Imran, M., & Bulathwela, S. (2026). The Correct Answer Trap: Pedagogically-Grounded Detection and Feedback for Hidden Misconceptions. PEAF 2026: Workshop on Pedagogical Evaluation of Automated Feedback. https://doi.org/10.48550/arXiv.2606.23205

`q2 · i?` · `causal · r2`

Ablation experiment: the same model (Gemma 4 26B) marked the same 3,702-response test set, from 15 mathematics questions, with and without the mark scheme in its prompt. The paper reports the false positive rate rising "from 18.0% to 25.4%" with p < 0.001, while detection of true misconceptions (TM) is described as unchanged, with no figure given and only 61 such cases; no effect size is printed.

> "An ablation removing the mark scheme from Gemma 4’s prompt leaves TM detection unchanged but raises the TC false positive rate from 18.0% to 25.4% (𝑝 < 0.001)."

## Discussion


## Related Claims
- [A reasoning-capable open-weight model flagged 84% of misconceptions hidden behind correct maths answers, but at their real frequency false alarms outnumbered genuine detections about 8 to 1](reasoning-model-detection-false-alarm-tradeoff.md) — related
- [At natural TM prevalence (1.6%), even the best model generates roughly 4.3 false alarms per genuine detection, making fully automated stand-alone screening not viable on its own](false-alarms-make-standalone-screening-impractical.md) — related
- [A task-specific prompt with explicit guidance about correct-answer cases significantly outperforms literature-based PedCoT prompting on TM test cases (84% vs 59% accuracy)](task-specific-prompt-beats-pedcot-prompting.md) — related
- [Rewording a language model's marking prompt changed its balanced accuracy by 1 percentage point, while redesigning the rubric lowered it by 27 points](rubric-structure-part-of-assessment-construct.md) — related
- [Frontier LLMs achieve the best balance between detecting misconceptions in correct-answer cases and not over-flagging correct students, while fine-tuned local models achieve under 58% TM recall](frontier-llms-best-balance-tm-detection.md) — related
- [Giving LLMs a mark scheme brought their grades closer to human grades on 90 AI-written physics solutions, most of all for GPT-4](mark-scheme-improves-llm-grading.md) — related
