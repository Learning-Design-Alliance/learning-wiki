---
type: claim
title: "In an error analysis, cross-language mistakes in classifying students' self-regulated learning were mostly linked to chemistry terms whose everyday translation differs from their subject meaning"
description: "In an error analysis, cross-language mistakes in classifying students' self-regulated learning were mostly linked to chemistry terms whose everyday translation differs from their subject meaning"
id: srl-transfer-errors-subject-specific-terminology
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: weak
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: conrad-borchers-2025
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/856"
    title: "Borchers, C., Zhang, J., Fleischer, H., Schanze, S., Aleven, V., & Baker, R. S. (2025). Large Language Models Generalize SRL Prediction to New Languages Within But Not Between Domains. Journal of Educational Data Mining, Volume 17, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/856"
    author: "Borchers, C., Zhang, J., Fleischer, H., Schanze, S., Aleven, V., & Baker, R. S."
    q: 1
    i: "?"
    kind: design
    rigour: 2
---

# In an error analysis, cross-language mistakes in classifying students' self-regulated learning were mostly linked to chemistry terms whose everyday translation differs from their subject meaning

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q1`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q1 i?` The main error theme in English-German transfer was subject terms, such as "cancel", that translate differently in chemistry than in everyday language; it was most common for enacting. [→ Conrad Borchers 2025](#conrad-borchers-2025)

## Evidence

### Conrad Borchers 2025

Borchers, C., Zhang, J., Fleischer, H., Schanze, S., Aleven, V., & Baker, R. S. (2025). Large Language Models Generalize SRL Prediction to New Languages Within But Not Between Domains. Journal of Educational Data Mining, Volume 17, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/856

`q1 · i?` · `design · r2`

Two researchers fluent in both languages independently coded the misclassified utterances from the chemistry tutors and agreed on themes. In chemistry and algebra "cancel" is "kürzen" or "streichen" in German, not the everyday "stornieren" or "kündigen", and enacting utterances with these words were misclassified. The authors suggest this may help explain the weak transfer for enacting; they did not test whether fine-tuning or a dictionary of subject terms would fix it.

> "The underlying theory of failure relates to the discrepancies between expert-based translations (of the tutoring systems) and commonplace translation (implicit in large language models)."

## Discussion


## Related Claims
- [Classifiers of self-regulated learning in think-aloud transcripts lost much of their accuracy when moved to a new subject as well as a new language, except for spotting when students realize an error](conditions-for-cross-language-srl-transfer.md) — related
- [Within chemistry tutoring, classifiers of self-regulated learning trained on English think-aloud transcripts worked on German ones and the reverse, with some loss of accuracy and weakest results for enacting](llm-srl-classifiers-transfer-across-languages-within-domain.md) — related
- [Mistranslated physics terms changed the meaning of some Force Concept Inventory questions, so the LLM gave answers that fitted the altered question but were wrong for the original](technical-term-mistranslations-change-physics-meaning.md) — related
