---
type: claim
title: "Classifiers of self-regulated learning in think-aloud transcripts lost much of their accuracy when moved to a new subject as well as a new language, except for spotting when students realize an error"
description: "Classifiers of self-regulated learning in think-aloud transcripts lost much of their accuracy when moved to a new subject as well as a new language, except for spotting when students realize an error"
id: conditions-for-cross-language-srl-transfer
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: weak
newest_evidence: 2025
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

# Classifiers of self-regulated learning in think-aloud transcripts lost much of their accuracy when moved to a new subject as well as a new language, except for spotting when students realize an error

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Between chemistry in German and formal logic in English, AUCs (0.5 is chance) were 0.64 to 0.71 for processing information and planning and about chance for enacting, but 0.87 to 0.90 for realizing errors. [→ Conrad Borchers 2025](#conrad-borchers-2025)

## Evidence

### Conrad Borchers 2025

Borchers, C., Zhang, J., Fleischer, H., Schanze, S., Aleven, V., & Baker, R. S. (2025). Large Language Models Generalize SRL Prediction to New Languages Within But Not Between Domains. Journal of Educational Data Mining, Volume 17, No 2. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/856

`q2 · i?` · `design · r2`

Classifiers built on OpenAI text embeddings were trained on think-aloud utterances from one group and tested on the other: English formal logic tutoring to German chemistry tutoring, and the reverse (324 English logic utterances and 584 German chemistry utterances; the whole study had 26 university students, 15 in the US and 11 in Germany, and the US students were spread over three tutors). AUCs were 0.674 and 0.635 for processing, 0.679 and 0.711 for planning, 0.545 and 0.506 for enacting (both intervals include 0.5) and 0.898 and 0.869 for realizing errors. Within chemistry, transfer from English to German was lower in the more scaffolded tutor, which used a strategy unfamiliar to German students, than in the less scaffolded one (enacting 0.624 against 0.706; processing 0.800 against 0.836), but these confidence intervals overlap. The authors' error analysis found that hints read aloud were often mistaken for planning, because the model could not see the tutor's hints.

> "Additionally, performance declines may be more pronounced in tutoring systems that feature extensive scaffolding and employ instructional strategies unfamiliar to the target population."

## Discussion


## Related Claims
- [Within chemistry tutoring, classifiers of self-regulated learning trained on English think-aloud transcripts worked on German ones and the reverse, with some loss of accuracy and weakest results for enacting](llm-srl-classifiers-transfer-across-languages-within-domain.md) — related
- [In an error analysis, cross-language mistakes in classifying students' self-regulated learning were mostly linked to chemistry terms whose everyday translation differs from their subject meaning](srl-transfer-errors-subject-specific-terminology.md) — related
- [SRL behaviors can be reliably hand-coded from out-of-the-box automated think-aloud transcriptions](whisper-transcripts-srl-coding-feasibility.md) — related
