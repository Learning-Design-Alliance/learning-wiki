---
type: claim
title: "A small open-source Llama3 model agreed moderately to substantially with a human coder on the sentiment of pre-extracted student reflection quotes (κ = 0.52 to 0.67)"
description: "A small open-source Llama3 model agreed moderately to substantially with a human coder on the sentiment of pre-extracted student reflection quotes (κ = 0.52 to 0.67)"
id: llama3-substantial-kappa-sentiment-labeling-quotes
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: xiomara-gonzalez-2026
    resource: "https://doi.org/10.48550/arXiv.2605.27403"
    title: "Gonzalez, X., Fleming, G. C., Katz, A., Denton, M., & Deters, J. (2026). LLM-assisted sentiment analysis for integrated computational and qualitative mixed methods education research: A case study of students’ written reflection assignments. https://doi.org/10.48550/arXiv.2605.27403"
    author: "Gonzalez, X., Fleming, G. C., Katz, A., Denton, M., & Deters, J."
    q: 2
    i: "?"
    kind: qualitative
    rigour: 2
---

# A small open-source Llama3 model agreed moderately to substantially with a human coder on the sentiment of pre-extracted student reflection quotes (κ = 0.52 to 0.67)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · qualitative `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Agreement between Llama3 (8 billion parameters) and one human coder on positive, negative or neutral labels was moderate for Reflection 1 (κ = 0.52) and substantial for Reflection 3 (κ = 0.64) and Reflection 4 (κ = 0.67); the model could not reliably pick out the relevant quotes itself, and it tended to label as positive or negative statements the human read as neutral. [→ Xiomara Gonzalez 2026](#xiomara-gonzalez-2026)

## Evidence

### Xiomara Gonzalez 2026

Gonzalez, X., Fleming, G. C., Katz, A., Denton, M., & Deters, J. (2026). LLM-assisted sentiment analysis for integrated computational and qualitative mixed methods education research: A case study of students’ written reflection assignments. https://doi.org/10.48550/arXiv.2605.27403

`q2 · i?` · `qualitative · r2`

The first author's sentiment labels were compared with Llama3's for 535 quotes taken by hand from 51 students' study-abroad reflections at one university. The authors call all three kappas substantial, but on the scale they cite 0.52 is moderate. Prompts were revised to raise kappa, so agreement on new data may be lower. The human coder also revised some labels after seeing the model's, and the report does not say whether kappa was computed before or after that. Of the model's labels, 20% for Reflection 1, 8% for Reflection 3 and 7% for Reflection 4 were not identified by the human coder, partly because it gave several labels to one quote or labelled the prompt itself. The authors found that human review remained necessary.

> "The results indicated substantial for Reflection 1 (κ = 0.52), Reflection 3 (κ = 0.64), and Reflection 4 (κ = 0.67)."

## Discussion


## Related Claims
- [Back-translation evaluation outperforms LLM-as-a-Judge (code+image) in agreement with human raters across four models](backtranslation-outperforms-llm-judge-diagram-agreement.md) — related
- [Human-LLM agreement on a complex multi-label codebook falls well below human-human agreement, while LLM-LLM agreement is comparable to human-human agreement](human-llm-agreement-gap-jaccard.md) — a broader claim this one bears on
- [The cross-family LLM judge panel agrees with human domain experts on every judged axis, reaching the expert ceiling on answer-holding](educlaw-bench-judge-panel-human-validation.md) — related
- [The star-to-sentiment labeling rule agrees with human review-level labels at Cohen's kappa 0.66 with 82% accuracy on 3,000 RateMyProfessor teacher reviews](star-label-rule-kappa-066-82-percent.md) — related
- [A non-fine-tuned pre-trained sentiment analysis model achieves moderate agreement with human coders of student open-ended answers](pretrained-sa-moderate-agreement.md) — related
- [In a pilot study, leading LLMs showed promising but imperfect agreement with human coders extracting data from K-12 virtual-character studies](pilot-study-llm-agreement-virtual-character-studies.md) — related
- [Machine learning detects five of eight reflective-writing categories with substantial or almost perfect reliability and three with moderate reliability (Cohen's κ .53–.85)](ml-detects-reflection-categories-kappa-053-085.md) — related
- [The LLM-as-a-judge production scorer achieves substantial agreement with human rater majority vote (Cohen's kappa = 0.746, accuracy 92.3%)](l2-bench-judge-validation-kappa-0746.md) — related
- [LLMs show moderate agreement with human coders when extracting explicitly stated data from education studies](llms-moderate-agreement-explicit-data-extraction-education.md) — related
- [A fine-tuned BERT model achieves almost perfect agreement with human coders when classifying student self-affirmation essays, matching human-human reliability](fine-tuned-bert-matches-human-coders-self-affirmation-essays.md) — related
