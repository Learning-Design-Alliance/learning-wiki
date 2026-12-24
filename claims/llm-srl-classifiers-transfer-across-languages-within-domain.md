---
type: claim
title: "Within chemistry tutoring, classifiers of self-regulated learning trained on English think-aloud transcripts worked on German ones and the reverse, with some loss of accuracy and weakest results for enacting"
description: "Within chemistry tutoring, classifiers of self-regulated learning trained on English think-aloud transcripts worked on German ones and the reverse, with some loss of accuracy and weakest results for enacting"
id: llm-srl-classifiers-transfer-across-languages-within-domain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2025
recheck_by: 2028
sources:
  - id: conrad-borchers-2025
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/856"
    title: "Borchers, C., Zhang, J., Fleischer, H., Schanze, S., Aleven, V., & Baker, R. S. (2025). Large Language Models Generalize SRL Prediction to New Languages Within But Not Between Domains. Journal of Educational Data Mining, Volume 17, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/856"
    author: "Borchers, C., Zhang, J., Fleischer, H., Schanze, S., Aleven, V., & Baker, R. S."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Within chemistry tutoring, classifiers of self-regulated learning trained on English think-aloud transcripts worked on German ones and the reverse, with some loss of accuracy and weakest results for enacting

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Cross-language AUCs were 0.77 to 0.86 for processing information, planning and realizing errors but 0.66 to 0.71 for enacting, against 0.79 to 0.89 when trained and tested in the same language. [→ Conrad Borchers 2025](#conrad-borchers-2025)

## Evidence

### Conrad Borchers 2025

Borchers, C., Zhang, J., Fleischer, H., Schanze, S., Aleven, V., & Baker, R. S. (2025). Large Language Models Generalize SRL Prediction to New Languages Within But Not Between Domains. Journal of Educational Data Mining, Volume 17, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/856

`q2 · i?` · `design · r2`

Classifiers using OpenAI's text-embedding-3-small were trained on utterances coded by researchers, from students thinking aloud in two chemistry tutors, and tested on the other language without adaptation (584 German utterances from 11 students; the English chemistry utterances came from the US sample of 15). English-to-German and German-to-English AUCs were 0.807 and 0.858 for processing, 0.781 and 0.768 for planning, 0.660 and 0.709 for enacting, and 0.849 and 0.854 for realizing errors. Same-language cross-validation gave 0.893, 0.878, 0.821 and 0.885 in English and 0.863, 0.826, 0.792 and 0.894 in German; the authors put the loss at about 0.1 AUC except for realizing errors. They report slightly better transfer from German to English for processing and enacting, though the confidence intervals of the two directions overlap. One researcher coded all the German utterances, and both languages are well represented in the model's training data.

> "transfer performance was generally good, meaning that the AUCs were around 0.8 or higher, addressing RQ1"

## Discussion


## Related Claims
- [Classifiers of self-regulated learning in think-aloud transcripts lost much of their accuracy when moved to a new subject as well as a new language, except for spotting when students realize an error](conditions-for-cross-language-srl-transfer.md) — related
- [In an error analysis, cross-language mistakes in classifying students' self-regulated learning were mostly linked to chemistry terms whose everyday translation differs from their subject meaning](srl-transfer-errors-subject-specific-terminology.md) — related
- [Bilingual instruction pairs transfer technique knowledge across languages, more strongly to Indo-Aryan (∆TF = +3.2) than Dravidian (∆TF = +1.8) languages](bilingual-pairs-cross-lingual-technique-transfer.md) — related
