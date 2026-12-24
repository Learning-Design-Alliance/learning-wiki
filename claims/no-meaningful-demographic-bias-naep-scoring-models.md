---
type: claim
title: "Large language models scoring ten NAEP maths items showed no meaningful demographic bias relative to human scores"
description: "Large language models scoring ten NAEP maths items showed no meaningful demographic bias relative to human scores"
id: no-meaningful-demographic-bias-naep-scoring-models
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-24
recheck_by: 2028
sources:
  - id: morris-2025
    resource: "https://doi.org/10.1007/s40593-024-00418-w"
    title: "Morris, W., Holmes, L., Choi, J. S., & Crossley, S. (2025). Automated Scoring of Constructed Response Items in Math Assessment Using Large Language Models. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00418-w"
    author: "Morris, W., Holmes, L., Choi, J. S., & Crossley, S."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Large language models scoring ten NAEP maths items showed no meaningful demographic bias relative to human scores

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2028: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Pairwise standardized mean differences between demographic groups showed no evidence of bias, and in a linear mixed-effects model demographic variables explained almost none of the prediction error (marginal R² = 0.0003); the one significant effect was a score 0.02 points lower for American Indian/Alaska Native students than for White students. [→ Morris 2025](#morris-2025)

## Evidence

### Morris 2025

Morris, W., Holmes, L., Choi, J. S., & Crossley, S. (2025). Automated Scoring of Constructed Response Items in Math Assessment Using Large Language Models. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-024-00418-w

`q2 · i?` · `design · r2`

The article reports a post-hoc bias analysis using pairwise SMDs and a linear mixed-effects regression on prediction error. The article states that "No pairwise Standardized Mean Difference value was greater than 1.6e-8" and that the marginal R² was 0.0003, concluding no meaningful demographic bias. Error was measured against human scores, so any bias in the human scoring was not examined.

> "No pairwise Standardized Mean Difference value was greater than 1.6e-8, indicating no evidence of bias toward or against any specific demographic group contained in the training dataset."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does automated scoring treat learners from different language, gender or income groups as human markers do?* This table gathers the studies behind this claim and the 6 narrower claims that bear on it: **7 distinct studies** (3 design, 2 associational, 1 review, 1 causal), `q2`, 0 of 7 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Morris 2025](https://doi.org/10.1007/s40593-024-00418-w) | q2 · design · r2 | i? | this claim |
| [Henkel 2025](https://doi.org/10.1007/s40593-024-00435-9) | q2 · design · r2 | i? | [No statistically significant evidence that the model scores Ghanaian students differently ](no-significant-asr-bias-gender-home-language.md) (supports) |
| Ye 2026 | q2 · design · r2 | i? | [A fine-tuned BERT model classified self-affirmation essays about equally well for stereoty](bert-consistent-performance-across-student-subgroups.md) (supports) |
| [Nico Andersen 2025](https://doi.org/10.1007/s40593-025-00495-5) | q2 · associational · r2 | i? | [The most accurate scorer showed no gender disparity but a small significant language-backg](language-bias-favors-foreign-speakers-roberta-svm.md) (qualifies) |
| [Kaşarcı İsmail 2026](https://doi.org/10.3390/bs16071050) | q2 · review · r2 | i? | [Stealth assessment in AI-GBL achieves accurate prediction of learner states, with bias aud](stealth-assessment-accuracy-and-bias-audits.md) (qualifies) |
| [Markus S. Feser & Paul L. Tschisgale 2026](https://doi.org/10.48550/arxiv.2607.28210) | q2 · associational · r2 | i? | [Lower linguistic quality of physics explanations went with higher odds that AI-based scori](ai-scoring-underestimates-linguistically-weak-physics-explanations.md) (qualifies) |
| [Guilherme Lichand 2026](https://doi.org/10.1038/s41539-026-00404-y) | q2 · causal · r2 | i? | [Scored by generative AI, PISA-like creativity items showed a high-SES advantage only when ](genai-scoring-replicates-ses-gap-patterns.md) (counts against) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [A baseline logistic-regression model predicting student pass/fail from virtual learning environment data had unequal true-positive rates across demographic subgroups](baseline-ml-models-biased-tpr-oulad.md) — reports the opposite
