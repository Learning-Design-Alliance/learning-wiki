---
type: claim
title: "A fine-tuned BERT classifier found only 57% of the misconceptions hidden behind correct maths answers while catching every wrong-answer case"
description: "A fine-tuned BERT classifier found only 57% of the misconceptions hidden behind correct maths answers while catching every wrong-answer case"
id: fine-tuned-classifiers-miss-correct-answer-misconceptions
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

# A fine-tuned BERT classifier found only 57% of the misconceptions hidden behind correct maths answers while catching every wrong-answer case

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` A BERT-base classifier fine-tuned on Eedi responses detects only 57.4% of true-misconception (correct answer, flawed reasoning) cases (95% CI 44.5 to 69.4, 61 cases) while achieving 100% recall on wrong-answer cases. [→ Moiz Imran 2026](#moiz-imran-2026)

## Evidence

### Moiz Imran 2026

Imran, M., & Bulathwela, S. (2026). The Correct Answer Trap: Pedagogically-Grounded Detection and Feedback for Hidden Misconceptions. PEAF 2026: Workshop on Pedagogical Evaluation of Automated Feedback. https://doi.org/10.48550/arXiv.2606.23205

`q2 · i?` · `design · r2`

Evaluation of a fine-tuned BERT-base classifier on a held-out test set of 3,702 real student responses from the Eedi mathematics platform, 61 of them true misconceptions (TM). It wrongly flagged 0.7% of students with correct reasoning. All responses came from 15 questions, and two questions account for 71% of the hidden misconceptions in the dataset. The paper reports "57% of correct-answer misconceptions" detected with "FM recall 100%"; Table 1 prints TM detection 57.4 [44.5, 69.4].

> "BERT detects only 57% of correct-answer misconceptions despite near-perfect wrong-answer classification (FM recall 100%)."

## Discussion


## Related Claims
- [On the PRM800K validation dataset, detection rates dropped by 10.5 percentage points when final answers were correct, consistent with the correct answer trap extending beyond the Eedi data](cat-extends-to-prm800k-validation.md) — related
- [Frontier LLMs achieve the best balance between detecting misconceptions in correct-answer cases and not over-flagging correct students, while fine-tuned local models achieve under 58% TM recall](frontier-llms-best-balance-tm-detection.md) — possibly the same claim (merge candidate)
- [Five common machine-learning adjustments gave no reliable gain over a fine-tuned BERT classifier in finding misconceptions hidden behind correct answers](standard-ml-interventions-no-detection-gain.md) — related
- [A reasoning-capable open-weight model flagged 84% of misconceptions hidden behind correct maths answers, but at their real frequency false alarms outnumbered genuine detections about 8 to 1](reasoning-model-detection-false-alarm-tradeoff.md) — related
- [A task-specific prompt with explicit guidance about correct-answer cases significantly outperforms literature-based PedCoT prompting on TM test cases (84% vs 59% accuracy)](task-specific-prompt-beats-pedcot-prompting.md) — related
- [LLMs systematically underestimate fraction items whose difficulty is driven by misconceptions (the \"Easy Trap\")](easy-trap-fraction-items-underestimated-by-llms.md) — related
- [GPT-4's error-diagnosis accuracy varies by error type: near-perfect on correct answers, weakest on Wrong Field and multiple-error responses](gpt4-diagnosis-accuracy-varies-by-error-type.md) — related
- [Fine-tuned GPT-3.5 surpassed fine-tuned BERT in automatic scoring of science written responses, with a statistically significant 9.1% average accuracy increase](finetuned-gpt35-surpasses-bert-science-scoring.md) — related
- [Rewording a language model's marking prompt changed its balanced accuracy by 1 percentage point, while redesigning the rubric lowered it by 27 points](rubric-structure-part-of-assessment-construct.md) — related
