---
type: claim
title: "Inter-annotator agreement was moderate (combined mean Fleiss's κ of 0.62 across 23 groups), yet most students reported having reached consensus"
description: "Inter-annotator agreement was moderate (combined mean Fleiss's κ of 0.62 across 23 groups), yet most students reported having reached consensus"
id: moderate-kappa-versus-perceived-consensus-gap
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-10-20
sources:
  - id: ralf-raumanns-2026
    resource: "https://doi.org/10.48550/arxiv.2607.20149"
    title: "Ralf Raumanns, Theresa Elstner, Louis Ferger-Andrews, Louise M. Carlsen, Martin Potthast, Gerard Schouten, Josien P. W. Pluim, and Veronika Cheplygina. (2026). Data annotations as pedagogical hints: from subjective labels to critical thinking. https://arxiv.org/abs/2607.20149 [doi:10.48550/arxiv.2607.20149](https://doi.org/10.48550/arxiv.2607.20149)"
    author: Ralf Raumanns, Theresa Elstner, Louis Ferger-Andrews, Louise M. Carlsen, Martin Potthast, Gerard Schouten, Josien P. W. Pluim, and Veronika Cheplygina
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: ralf-raumanns-2026-2
    resource: "https://arxiv.org/abs/2607.20149"
    title: "Ralf Raumanns, Theresa Elstner, Louis Ferger-Andrews, Louise M. Carlsen, Martin Potthast, Gerard Schouten, Josien P. W. Pluim, and Veronika Cheplygina. (2026). Data annotations as pedagogical hints: from subjective labels to critical thinking. https://arxiv.org/abs/2607.20149"
    author: Ralf Raumanns, Theresa Elstner, Louis Ferger-Andrews, Louise M. Carlsen, Martin Potthast, Gerard Schouten, Josien P. W. Pluim, and Veronika Cheplygina
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Inter-annotator agreement was moderate (combined mean Fleiss's κ of 0.62 across 23 groups), yet most students reported having reached consensus

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-10-20 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q2 i?` Fleiss's κ computed for 23 student groups showed a combined mean of 0.62, indicating the intended subjectivity was present in the dataset. [→ Ralf Raumanns 2026](#ralf-raumanns-2026)
`q2 i?` Students who reported group consensus despite moderate measured agreement may treat any convergence as success, and even students who computed κ themselves did not change their conceptual framework. [→ Ralf Raumanns 2026](#ralf-raumanns-2026)

## Evidence

### Ralf Raumanns 2026

Ralf Raumanns, Theresa Elstner, Louis Ferger-Andrews, Louise M. Carlsen, Martin Potthast, Gerard Schouten, Josien P. W. Pluim, and Veronika Cheplygina. (2026). Data annotations as pedagogical hints: from subjective labels to critical thinking. https://arxiv.org/abs/2607.20149 [doi:10.48550/arxiv.2607.20149](https://doi.org/10.48550/arxiv.2607.20149)

`q2 · i?` · `design · r2`

Objective agreement analysis of group annotation files: nine Fontys groups (mean κ 0.60, range 0.27–0.78) and fourteen ITU groups (mean κ 0.64, range 0.42–0.82). The article calls the gap between perceived and measured agreement noteworthy.

> "In general, the combined mean κ in all 23 groups was 0.62, indicating moderate agreement. The moderate level of agreement indi- cates that the intended degree of subjectivity is indeed present in the dataset."

### Ralf Raumanns 2026 (2)

Ralf Raumanns, Theresa Elstner, Louis Ferger-Andrews, Louise M. Carlsen, Martin Potthast, Gerard Schouten, Josien P. W. Pluim, and Veronika Cheplygina. (2026). Data annotations as pedagogical hints: from subjective labels to critical thinking. https://arxiv.org/abs/2607.20149

`q2 · i?` · `design · r2`

Authors' interpretation of the mismatch between survey-reported consensus and computed Fleiss's κ. Computing the agreement metric alone did not shift students' conceptual framing, per the authors.

> "Students who reported group consensus despite moderate agreement may treat any convergence as success, failing to recognise that the remaining disagree- ment reflects the task's subjectivity. Even when the Fontys students calculated κ themselves, the issue remained"

## Discussion


## Related Claims

- [Automated judging aligns strongly with three domain experts (r = 0.82 for role fidelity) but exhibits a conservative bias, scoring ethical deviation 0.08 points lower than humans](automated-judge-human-alignment-conservative-bias.md) — related
- [NLP models in LA studies typically reach moderate agreement (mean Cohen's kappa 0.54) and mean accuracy 0.79, with deep learning models outperforming others in most studies from 2021 onward](nlp-la-performance-kappa-accuracy-benchmarks.md) — a broader claim this one bears on
- [Making trustworthiness metrics and visualizations explicit increased inter-rater reliability among learning engineers evaluating LLM responses](trustworthiness-metrics-visualizations-increase-expert-agreement.md) — related
- [Agreement metrics and expert quality judgments diverge in both directions: human consensus can encode shared conservative bias that the verifier rejects in favor of LLM coding](agreement-quality-divergence-human-consensus-bias.md) — related
- [Inter-rater agreement among the 20 expert teachers was low, at or below chance across QM criteria](low-inter-rater-agreement-qm-criteria.md) — related
- [Judging learning-objective alignment of generated MCQs is more subjective than answering them, with only moderate human agreement](lo-alignment-judgment-more-subjective-than-answering.md) — related
- [Systems Thinking Practices is the hardest CT construct to code reliably for both human raters and the LLM, requiring more explicitly operationalized rubrics](stp-low-reliability-complex-construct.md) — related
- [Inter-rater agreement among pre-service teachers is low regardless of grading approach or essay quality](low-inter-rater-agreement-preservice-grading.md) — reports the opposite
- [Lower model performance on Prompt 2 tracks poor inter-annotator agreement (QWK 0.560 vs 0.758)](prompt2-low-performance-tracks-annotator-agreement.md) — related
- [Agreement between prompting strategies was moderate to substantial (Cohen's κ 0.518–0.632; Fleiss' κ = 0.571)](moderate-substantial-agreement-prompting-strategies.md) — related
- [Student–expert agreement on bias assessment improves significantly after EBD training](student-expert-agreement-improves-post-ebd-training.md) — related
- [Trained SPs achieved moderate-to-substantial inter-rater reliability across history-taking subscales, with lowest agreement for Professionalism & Communication](sp-inter-rater-reliability-kappa.md) — related
- [Inter-student diagnostic agreement was moderate for third-year and moderate-good for fifth-year students (Fleiss' Kappa 0.42 and 0.48)](fleiss-kappa-moderate-student-diagnostic-agreement.md) — related
- [The OD marking rubric achieved fair-to-good inter-rater reliability, with higher agreement in the expert CR examiner group than the typical examiner group](od-rubric-fair-to-good-inter-rater-reliability.md) — related
- [Post-training inter-reader reliability of PD-L1 high versus low/negative classification was moderately reliable at all three cut-offs (Fleiss' Kappa 0.581, 0.556, 0.535)](fleiss-kappa-moderate-all-cut-offs.md) — related
- [Human inter-annotator agreement and dataset recall of 75.5 validate the benchmark's coverage of high-quality Socratic utterances](human-ita-dataset-recall-validation.md) — related
- [Expert-based re-annotation with reconciliation raises Fleiss's κ from 0.486 to 0.851, with GPT-4 and PaLM2 near expert reliability and MTurk near random](expert-reconciliation-raises-fleiss-kappa.md) — related
- [Multi-label annotation of toxic text yields higher alignment with external ML classifiers than forced single-label consensus, though not always higher inter-annotator agreement](multi-label-annotation-higher-classifier-alignment.md) — related
- [Inter-rater agreement on ovarian cancer infiltration ranges from substantial to very good across sites, lowest in the upper abdomen and highest in the pelvis](substantial-very-good-inter-rater-agreement-ultrasound-staging.md) — related
- [Expert human evaluators judge most INSTRUCTKG nodes and triplets correct, with substantial inter-annotator agreement](instructkg-human-evaluation-node-triplet-accuracy.md) — related
