---
type: claim
title: "A fine-tuned BERT model coded 134 student essays for self-affirmation with accuracy of 0.93, against 0.90 for GPT-4 given instructions only and 0.86 for a Naive Bayes classifier; its lead over Naive Bayes was reliable against one human coder but not the other"
description: "A fine-tuned BERT model coded 134 student essays for self-affirmation with accuracy of 0.93, against 0.90 for GPT-4 given instructions only and 0.86 for a Naive Bayes classifier; its lead over Naive Bayes was reliable against one human coder but not the other"
id: bert-outperforms-naive-bayes-and-gpt4-essay-coding
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: mixed
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: ye-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    title: "Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    author: "Ye, C., Borman, T. H., & Borman, G. D."
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: ye-2026-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    title: "Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    author: "Ye, C., Borman, T. H., & Borman, G. D."
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# A fine-tuned BERT model coded 134 student essays for self-affirmation with accuracy of 0.93, against 0.90 for GPT-4 given instructions only and 0.86 for a Naive Bayes classifier; its lead over Naive Bayes was reliable against one human coder but not the other

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` BERT reached accuracy of 0.93 and F1 of 0.95, GPT-4 with instructions only 0.90 and 0.93, and Naive Bayes 0.86 and 0.88; no significance test of BERT against GPT-4 is reported. [→ Ye 2026](#ye-2026)
`q3 i?` Judged against the second human coders, BERT was right on more essays than Naive Bayes (127 against 115 of 134, McNemar p = 0.004); judged against the original coders, no reliable difference was detected (125 against 119, p = 0.167). [→ Ye 2026 (2)](#ye-2026-2)

## Evidence

### Ye 2026

Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974

`q3 · i?` · `design · r2`

Three classifiers were compared on the same 134 essays by seventh graders, coded by two people and kept out of training (Table 2). BERT and Naive Bayes were trained on essays already coded by project staff, from a trial whose sample has writing from 7,239 students; GPT-4 was only given a prompt. BERT's accuracy was 0.92 for Black and Hispanic students and 0.94 for other students, with F1 of 0.95 for both. The result concerns one coding task and short essays (71 words on average).

> "In contrast, the BERT model achieved an accuracy of 0.93 and an F1 score of 0.95, reflecting its advanced capability to capture nuanced patterns in the text data."

### Ye 2026 (2)

Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974

`q3 · i?` · `design · r2`

McNemar's tests on paired predictions for the 134 double-coded essays. The answer depended on whose codes were taken as correct, so the lead over the simpler classifier is not settled by this test set.

> "McNemar’s test produced a test statistic of 6.72 and a p-value of 0.004, suggesting that BERT performed significantly better than the Naive Bayes model at the 0.01 level."

## Discussion


## Related Claims
- [The fine-tuned BERT model's classification performance is consistent across stereotype-threatened and non-threatened students and other demographic subgroups](bert-consistent-performance-across-student-subgroups.md) — related
- [Giving GPT-4 up to six example essays did not appreciably improve its coding of student essays for self-affirmation over instructions alone, with accuracy staying at 0.89 to 0.91](gpt4-zero-shot-below-finetuned-bert-fewshot-plateau.md) — related
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [The fine-tuned BERT model generalizes to an external dataset collected by a different research team, maintaining almost perfect agreement with human coders](bert-generalizes-external-self-affirmation-dataset.md) — related
- [When a fine-tuned BERT model coding student essays as self-affirming or not disagreed with the first human coder (9 of 134 essays), it mostly erred toward self-affirming, and a second human coder sided with the model in 6 of the 9](bert-error-pattern-false-positives-align-double-coding.md) — related
- [The proposed framework outperforms fine-tuned BERT, Instructor-LM, GPT-4, and RAPT on TeacherEval-2023 across consistency, credibility, calibration, and fairness metrics](llm-teacher-assessment-outperforms-baselines-teachereval.md) — related
