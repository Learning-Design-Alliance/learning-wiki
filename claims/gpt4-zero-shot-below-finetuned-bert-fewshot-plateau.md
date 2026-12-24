---
type: claim
title: "Giving GPT-4 up to six example essays did not appreciably improve its coding of student essays for self-affirmation over instructions alone, with accuracy staying at 0.89 to 0.91"
description: "Giving GPT-4 up to six example essays did not appreciably improve its coding of student essays for self-affirmation over instructions alone, with accuracy staying at 0.89 to 0.91"
id: gpt4-zero-shot-below-finetuned-bert-fewshot-plateau
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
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

# Giving GPT-4 up to six example essays did not appreciably improve its coding of student essays for self-affirmation over instructions alone, with accuracy staying at 0.89 to 0.91

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` With instructions only, GPT-4 reached accuracy of 0.90, precision 0.89, recall 0.97 and F1 0.93, and agreed with human coders at a Cohen's kappa of about 0.78, below the 0.83 between two human coders. [→ Ye 2026](#ye-2026)
`q3 i?` Adding 2, 4 or 6 example essays to the prompt left GPT-4's accuracy between 0.89 and 0.91. [→ Ye 2026 (2)](#ye-2026-2)

## Evidence

### Ye 2026

Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974

`q3 · i?` · `design · r2`

GPT-4 was given a prompt describing the task and run at temperature 0 on seventh-grade essays that two people had coded (134 essays). A BERT model fine-tuned on coded essays reached accuracy of 0.93 and kappa of 0.85 on the same set; the gap was not tested for significance. Like BERT, GPT-4 tended to call enthusiastic or positive essays self-affirming when they stated no personal value.

> "On the same test set of essays, GPT-4 achieved an accuracy of 0.90, with a precision of 0.89, recall of 0.97, and F1 of 0.93."

### Ye 2026 (2)

Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974

`q3 · i?` · `design · r2`

Prompts with 2, 4 or 6 example essays of mixed length were compared with instructions alone, and repeated with other sets of examples, with similar results. The authors say the improvement was not significant but print no test. They suggest the model may already understand the task, or that a few examples cannot settle essays that are ambiguous.

> "We tried up to 6 examples with representative texts, but GPT-4’s accuracy remained in the 0.89–0.91 range."

## Discussion


## Related Claims

- [The fine-tuned BERT model's classification performance is consistent across stereotype-threatened and non-threatened students and other demographic subgroups](bert-consistent-performance-across-student-subgroups.md) — related
- [When a fine-tuned BERT model coding student essays as self-affirming or not disagreed with the first human coder (9 of 134 essays), it mostly erred toward self-affirming, and a second human coder sided with the model in 6 of the 9](bert-error-pattern-false-positives-align-double-coding.md) — related
- [A fine-tuned BERT model coded 134 student essays for self-affirmation with accuracy of 0.93, against 0.90 for GPT-4 given instructions only and 0.86 for a Naive Bayes classifier; its lead over Naive Bayes was reliable against one human coder but not the other](bert-outperforms-naive-bayes-and-gpt4-essay-coding.md) — related
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [LLM agreement with human examiners is limited in fast mode and improves in reasoning or thinking modes](llm-fast-mode-limited-thinking-mode-better-agreement.md) — related
- [Prompting with category information or few-shot examples yields limited improvement in distribution alignment, with zero-shot closest for most models](prompting-strategies-limited-alignment-gain.md) — related
- [The proposed framework outperforms fine-tuned BERT, Instructor-LM, GPT-4, and RAPT on TeacherEval-2023 across consistency, credibility, calibration, and fairness metrics](llm-teacher-assessment-outperforms-baselines-teachereval.md) — related
- [The FastFit classifier slightly outperforms GPT-4 used directly under the same closed-label prompt on the same gold set (0.800 vs. 0.786 accuracy)](fastfit-outperforms-gpt4-direct-classification.md)
- [Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding](prompt-type-minimal-impact-llm-coding.md) — related
