---
type: claim
title: "When a fine-tuned BERT model coding student essays as self-affirming or not disagreed with the first human coder (9 of 134 essays), it mostly erred toward self-affirming, and a second human coder sided with the model in 6 of the 9"
description: "When a fine-tuned BERT model coding student essays as self-affirming or not disagreed with the first human coder (9 of 134 essays), it mostly erred toward self-affirming, and a second human coder sided with the model in 6 of the 9"
id: bert-error-pattern-false-positives-align-double-coding
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: weak
newest_evidence: 2026
sources:
  - id: ye-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    title: "Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    author: "Ye, C., Borman, T. H., & Borman, G. D."
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: ye-2026-2
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    title: "Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974"
    author: "Ye, C., Borman, T. H., & Borman, G. D."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# When a fine-tuned BERT model coding student essays as self-affirming or not disagreed with the first human coder (9 of 134 essays), it mostly erred toward self-affirming, and a second human coder sided with the model in 6 of the 9

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Against the first human coder, the model wrongly called essays self-affirming more often (0.05) than it missed self-affirming ones (0.01). [→ Ye 2026](#ye-2026)
`q2 i?` In 6 of the 9 essays where the model and the first coder disagreed, a second human coder, working without sight of the first rating, gave the same code as the model. [→ Ye 2026 (2)](#ye-2026-2)

## Evidence

### Ye 2026

Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974

`q2 · i?` · `design · r2`

Confusion matrix (Figure 1) for 134 seventh-grade essays coded by two people and kept out of model training. The model was slightly more likely to call an essay self-affirming when the first coder had not, which the authors say calls for careful interpretation where a false positive matters. The counts are small and no test of the difference is reported.

> "The model exhibited a higher number of false positives (0.05) compared to false negatives (0.01) for the self-affirming attribute."

### Ye 2026 (2)

Ye, C., Borman, T. H., & Borman, G. D. (2026). Automating Self-Affirmation Essay Coding: Fine-Tuned BERT Performance Comparable to Human Coders and Comparison with GPT-4. Journal of Educational Data Mining, 18(1). https://jedm.educationaldatamining.org/index.php/JEDM/article/view/974

`q2 · i?` · `design · r2`

The authors read the 9 disagreements (Table 4). In 6 the model and the second coder agreed against the first, and the authors judged their code the more reasonable. In the other 3 the model differed from both coders: they judged it wrong on two and right on one, and call its performance mixed in edge cases. They recommend that users of the model still have people double-code a random sample.

> "a closer analysis reveals that in the majority of disagreement cases (6 out of 9), the model’s predictions aligned with those from a second round of human coding"

## Discussion


## Related Claims
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
- [Giving GPT-4 up to six example essays did not appreciably improve its coding of student essays for self-affirmation over instructions alone, with accuracy staying at 0.89 to 0.91](gpt4-zero-shot-below-finetuned-bert-fewshot-plateau.md) — related
- [A fine-tuned BERT model coded 134 student essays for self-affirmation with accuracy of 0.93, against 0.90 for GPT-4 given instructions only and 0.86 for a Naive Bayes classifier; its lead over Naive Bayes was reliable against one human coder but not the other](bert-outperforms-naive-bayes-and-gpt4-essay-coding.md) — related
