---
type: claim
title: "A reasoning-capable open-weight model flagged 84% of misconceptions hidden behind correct maths answers, but at their real frequency false alarms outnumbered genuine detections about 8 to 1"
description: "A reasoning-capable open-weight model flagged 84% of misconceptions hidden behind correct maths answers, but at their real frequency false alarms outnumbered genuine detections about 8 to 1"
id: reasoning-model-detection-false-alarm-tradeoff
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
    kind: design
    rigour: 2
---

# A reasoning-capable open-weight model flagged 84% of misconceptions hidden behind correct maths answers, but at their real frequency false alarms outnumbered genuine detections about 8 to 1

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Gemma 4 26B with the graduated rubric detects 83.6% of hidden misconceptions (95% CI 72.1 to 91.4, 61 cases) and flags a further 11.5% for clarification, but at 1.6% prevalence achieves only 10.9% positive predictive value. [→ Moiz Imran 2026](#moiz-imran-2026)

## Evidence

### Moiz Imran 2026

Imran, M., & Bulathwela, S. (2026). The Correct Answer Trap: Pedagogically-Grounded Detection and Feedback for Hidden Misconceptions. PEAF 2026: Workshop on Pedagogical Evaluation of Automated Feedback. https://doi.org/10.48550/arXiv.2606.23205

`q2 · i?` · `design · r2`

Results evaluation of Gemma 4 26B on the 3,702-response test set. Table 1 prints TM detection 83.6 [72.1, 91.4] and a false positive rate of 18.0% among 2,221 students with correct reasoning. Gemini 3 Flash detected 70.5% [57.7, 80.9] with 8.9% false positives. The test set came from 15 mathematics questions on one platform. The authors conclude a teacher in the loop is needed and propose a follow-up question before any teacher alert, which has not been tried with students. The quoted sentence reports the "10.9% positive predictive value" at 1.6% prevalence.

> "However, at 1.6% prevalence, even 84% detection with 18% false positive rate yields only 10.9% positive predictive value (roughly 8 false alarms per genuine detection)."

## Discussion


## Related Claims
- [Validator false-negative cases reveal structural reasoning weaknesses, including answer-schema misinterpretation and internal inconsistency](code-gen-validator-fn-reasoning-weaknesses.md) — related
- [At natural TM prevalence (1.6%), even the best model generates roughly 4.3 false alarms per genuine detection, making fully automated stand-alone screening not viable on its own](false-alarms-make-standalone-screening-impractical.md) — related
- [Frontier LLMs achieve the best balance between detecting misconceptions in correct-answer cases and not over-flagging correct students, while fine-tuned local models achieve under 58% TM recall](frontier-llms-best-balance-tm-detection.md) — related
- [Giving a language model the mark scheme cut false alarms against students with correct reasoning from 25.4% to 18.0% but did not help it find hidden misconceptions](mark-scheme-reduces-false-positives.md) — related
- [A fine-tuned BERT classifier found only 57% of the misconceptions hidden behind correct maths answers while catching every wrong-answer case](fine-tuned-classifiers-miss-correct-answer-misconceptions.md) — related
- [Effects of AI-generated test case feedback depend critically on feedback validity](test-case-feedback-effects-depend-on-validity.md) — related
- [Five common machine-learning adjustments gave no reliable gain over a fine-tuned BERT classifier in finding misconceptions hidden behind correct answers](standard-ml-interventions-no-detection-gain.md) — related
- [A task-specific prompt with explicit guidance about correct-answer cases significantly outperforms literature-based PedCoT prompting on TM test cases (84% vs 59% accuracy)](task-specific-prompt-beats-pedcot-prompting.md) — related
