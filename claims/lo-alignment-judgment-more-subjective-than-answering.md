---
type: claim
title: Judging learning-objective alignment of generated MCQs is more subjective than answering them, with only moderate human agreement
description: Judging learning-objective alignment of generated MCQs is more subjective than answering them, with only moderate human agreement
id: lo-alignment-judgment-more-subjective-than-answering
aliases: [gtv-lo-alignment-moderate-subjective-agreement]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
source_checked: 2026-12-24
sources:
  - id: lo-alignment-agreement-1
    title: lo-alignment-agreement-1
    q: 3
    i: "?"
    kind: design
    rigour: 2
  - id: lo-alignment-agreement-2
    title: lo-alignment-agreement-2
    q: 3
    i: "?"
    kind: design
    rigour: 2
---

# Judging learning-objective alignment of generated MCQs is more subjective than answering them, with only moderate human agreement

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 design `r2` · `q3`
> **Currency** · no dated study recorded · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims

`q3 i?` Human judges reached only moderate agreement on whether MCQs test a given learning objective (Fleiss' kappa = 0.58), lower than their agreement on correct answers (0.70). [→ lo-alignment-agreement-1](#lo-alignment-agreement-1)
`q3 i?` Gemini aligned slightly better with human judges on LO alignment (mean Cohen's kappa = 0.65) than Phi-2 did (0.62). [→ lo-alignment-agreement-2](#lo-alignment-agreement-2)

`q2 i?` Seven human judges achieved moderate agreement (Fleiss' kappa = 0.58) on learning-objective alignment, lower than their agreement on correct answers (0.70). [→ Yumou Wei 2026](#lo-alignment-agreement-2)

`q2 i?` Gemini agreed slightly better with human judges on LO alignment (mean Cohen's kappa = 0.65) than Phi-2 did (0.62), and Phi-2 and Gemini agreed best with each other (0.69). [→ Yumou Wei 2026 (2)](#lo-alignment-agreement-2)

## Evidence

### lo-alignment-agreement-1

Yumou Wei, John Stamper, and Paulo F. Carvalho. 2026. Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM, New York, NY, USA. https://doi.org/10.1145/3785022.3785100

`q3 · i?` · `design · r2`

In the same 64-MCQ evaluation, judges made binary Yes/No judgments on whether each MCQ tested a specified learning objective under control (original LO) and treatment (different LO) conditions. Agreement was moderate: "Fleiss' kappa = 0.58".

> "The seven human judges achieved moderate agreement with each other (Fleiss' kappa = 0.58), indicating that while there was some consensus among the human judges, there were also notable differences in their judgments regarding the alignment of MCQs with learning objectives."

### lo-alignment-agreement-2

Yumou Wei, John Stamper, and Paulo F. Carvalho. 2026. Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM, New York, NY, USA. https://doi.org/10.1145/3785022.3785100

`q3 · i?` · `design · r2`

Average pairwise Cohen's kappa with human judges on LO alignment was 0.65 (SE = 0.02) for Gemini versus 0.62 (SE = 0.08) for Phi-2, against a human-human baseline of 0.58. The article reports agreement statistics, not effect sizes.

> "Gemini achieved slightly better alignment with human judges (mean Cohen's kappa = 0.65, SE = 0.02)."

<!-- merged 2026-12-24 from gtv-lo-alignment-moderate-subjective-agreement: that page's entry for this study, which differed from the one above, kept verbatim.
### Yumou Wei 2026 (2)

Yumou Wei, John Stamper, and Paulo F. Carvalho. (2026). Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM. https://doi.org/10.1145/3785022.3785100

`q2 · i?`

Pairwise analysis (Figure 3a) of LO-alignment judgments: Gemini-human kappa = 0.65 (SE = 0.02), Phi-2-human 0.62 (SE = 0.08), human-human 0.58, Phi-2-Gemini 0.69. The article attributes Gemini's edge to better grasp of LO nuances.

> "Gemini achieved slightly better alignment with human judges (mean Cohen's kappa = 0.65, SE = 0.02)."
-->

<!-- merged 2026-12-24 from gtv-lo-alignment-moderate-subjective-agreement: that page's entry for this study, which differed from the one above, kept verbatim.
### Yumou Wei 2026

Yumou Wei, John Stamper, and Paulo F. Carvalho. (2026). Generate-Then-Validate: A Novel Question Generation Approach Using Small Language Models. In LAK26: 16th International Learning Analytics and Knowledge Conference (LAK 2026), Bergen, Norway. ACM. https://doi.org/10.1145/3785022.3785100

`q2 · i?`

In the same 64-MCQ human study, judges made Yes/No judgments on whether each MCQ tested a shown LO (control vs. mismatched LO conditions, 32 questions each, within-subject). Fleiss' kappa = 0.58 indicates moderate consensus.

> "The seven human judges achieved moderate agreement with each other (Fleiss' kappa = 0.58), indicating that while there was some consensus among the human judges, there were also notable differences in their judgments regarding the alignment of MCQs with learning objectives."
-->

## Discussion



## Related Claims

- [AI-generated assessment items frequently need faculty correction, supporting AI as a draft generator within quality assurance](genai-assessment-items-draft-generator-quality-assurance.md) — the general claim this finding bears on, with the studies behind it
- [Raising the answer-confidence threshold reduces the number of retained MCQs but substantially improves their quality](answer-confidence-threshold-trades-quantity-for-quality.md) — related
- [Gemini-2.5-Pro can effectively replicate human expert judgments when answering SLM-generated MCQs](gemini-surrogate-judge-replicates-human-answers.md) — related
- [MCQs generated by the generate-then-validate SLM pipeline are generally answerable and unambiguous, as judged by seven human experts](slm-generated-mcqs-answerable-unambiguous-human-judges.md) — related
- [Phi-2's answers to its own generated MCQs align with human experts at least as strongly as the experts agree with each other](phi2-answers-align-with-human-experts.md) — related
- [ChatGPT answered unsupervised web-based MCQ assessments with a mean accuracy of 70% (range 35–100%)](chatgpt-wba-mcq-mean-70-percent.md) — related
- [Student-perceived curricular alignment did not differ between AI and NLE MCQs or among ChatGPT, Gemini and NLE](perceived-alignment-does-not-differ-ai-vs-nle.md) — related
- [Inter-annotator agreement was moderate (combined mean Fleiss's κ of 0.62 across 23 groups), yet most students reported having reached consensus](moderate-kappa-versus-perceived-consensus-gap.md) — related
- [Agreement between prompting strategies was moderate to substantial (Cohen's κ 0.518–0.632; Fleiss' κ = 0.571)](moderate-substantial-agreement-prompting-strategies.md) — related
- [Student–expert agreement on bias assessment improves significantly after EBD training](student-expert-agreement-improves-post-ebd-training.md) — related
- [Subject-matter experts correctly labeled 400 of 570 learning-outcome pairs (70%), supporting the use of large language models in curriculum mapping.](expert-validation-70-percent-pairs.md) — related
- [Automated LLM evaluation of MCQ quality showed only moderate agreement with human evaluation](moderate-human-ai-evaluation-agreement-mcq.md) — related
- [The authors recommend a hybrid AI-human framework in which AI drafts MCQs and experts review, refine and validate them](hybrid-ai-human-mcq-workflow-recommendation.md) — related
- [MCQs generated by the generate-then-validate pipeline show substantial agreement among human expert judges on correct answers, with Phi-2 and Gemini agreeing with humans at least as strongly as humans agree with each other](gtv-mcqs-answerable-substantial-agreement.md) — related
