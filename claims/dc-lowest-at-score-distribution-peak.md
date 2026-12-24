---
type: claim
title: DC estimates tend to be lowest when the cut score is set at the peak of the score distribution, where inconsistent decisions are most likely
description: DC estimates tend to be lowest when the cut score is set at the peak of the score distribution, where inconsistent decisions are most likely
id: dc-lowest-at-score-distribution-peak
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-27
evidence_strength: moderate
newest_evidence: 2024
source_checked: 2026-12-23
recheck_by: 2027
sources:
  - id: wolkowitz-2024
    resource: "https://pareonline.net/getvn.asp?v=29&n=6"
    title: "Wolkowitz, A. A., & Smith, R. (2024). A Practical Comparison of Decision Consistency Estimates. Practical Assessment, Research & Evaluation, 29(6). https://pareonline.net/getvn.asp?v=29&n=6"
    author: "Wolkowitz, A. A., & Smith, R."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# DC estimates tend to be lowest when the cut score is set at the peak of the score distribution, where inconsistent decisions are most likely

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2024 · checked against its sources 2026-12-23 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly
> **Evidence quality** · No study behind this claim is a peer-reviewed article with a DOI: it rests on a source with no registered publication record (a web page, book or unpublished report). It is kept because 2 design pages cite it; treat it as a lead to check, not an established finding.

## Subclaims
`q2 i?` DC values tend to be lowest at the peak of a score distribution because that is where the chance of an inconsistent decision is highest. [→ Wolkowitz 2024](#wolkowitz-2024)

## Evidence

### Wolkowitz 2024

Wolkowitz, A. A., & Smith, R. (2024). A Practical Comparison of Decision Consistency Estimates. Practical Assessment, Research & Evaluation, 29(6). https://pareonline.net/getvn.asp?v=29&n=6

`q2 · i?` · `design · r2`

Observed in the Sim 1 results (Figure 2 and Table 7), where the lowest DC estimate for all three methods occurred at the mode (cut score of 100). The article explains that a high density of scores at or near the cut score increases possible inconsistent decisions.

> "This is an expected result since the DC values tend to be the lowest at the peak of a score distribution because this is the location of the highest chance of an inconsistent decision."

## Studies bearing on this claim

<!-- synthesis:start -->
*How far can a pass/fail or grade decision near a cut score be trusted, and how should its consistency be reported?* This table gathers the studies behind this claim and the 7 narrower claims that bear on it: **7 distinct studies** (3 design, 2 theoretical, 1 review, 1 associational), `q1`–`q2`, 0 of 7 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| Wolkowitz 2024 | q1 / q2 · design · r2 | i? | this claim; [Cohen's kappa can be low even when observed agreement is high, one reason it is not common](cohens-kappa-paradox-decision-consistency.md) (qualifies) |
| Gentile 1971 | q1 · theoretical · r1 | i? | [Grade cutoffs are arbitrary because adjacent scores receiving different grades are not sig](grade-cutoffs-arbitrary-adjacent-scores.md) (supports) |
| May 2009 | q2 · review · r2 | i? | [Reliability of state test scores tends to be highest near cut-scores or the mean and can b](conditional-reliability-low-at-score-tails.md) (qualifies) |
| [Matayoshi 2021](https://doi.org/10.1007/s40593-021-00240-8) | q2 · design · r2 | i? | [Misclassified assessments cluster near placement cut scores](misclassifications-cluster-near-cut-scores.md) (supports) |
| Cronbach 1997 | q2 · theoretical · r3 | i? | [Pupils whose true scores lie just above a classification boundary are misclassified downwa](misclassification-frequent-near-cut-scores.md) (supports) |
| Stephen Rhead 2016 | q2 · associational · r2 | i? | [Probability of receiving the definitive grade dips near grade boundaries, and wider grade ](grade-boundary-probability-dips.md) (supports) |
| [Loukas 2026](https://doi.org/10.1002/rcs.70215) | q2 · design · r2 | i? | [A deep-learning classifier of surgical skill is less accurate for scores near the median t](accuracy-declines-near-median-threshold.md) (supports) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [Criterion-referenced tests require empirically-based construct validation studies](criterion-referenced-tests-need-construct-validation.md) — the general claim this finding bears on, with the studies behind it
- [The greatest differences among the three DC estimates occur when the cut score is set at or near the mode of a skewed score distribution](dc-estimate-differences-largest-at-mode.md) — a narrower finding that bears on this claim
- [For skewed datasets, W-DC and LL-DC produce similar and preferred estimates, while PS-DC diverges at high-frequency scores](dc-methods-skewed-data-w-dc-ll-dc-preferred.md) — related
- [The LL-DC, PS-DC, and W-DC methods produce similar decision consistency estimates (within 0.044) for normally or close to normally distributed datasets](dc-methods-similar-normal-distributions.md) — related
- [Cohen's kappa can be low even when observed agreement is high, one reason it is not commonly used for pass/fail decision consistency](cohens-kappa-paradox-decision-consistency.md) — related
- [Reliability of state test scores tends to be highest near cut-scores or the mean and can be much lower for very high- or low-performing students](conditional-reliability-low-at-score-tails.md) — related
- [Measurement precision is strongest for students in the middle of the Spanish score distribution, with CSEM near the 3.3 RIT target](spanish-csem-middle-deciles-most-precise.md) — related
- [Grade cutoffs are arbitrary because adjacent scores receiving different grades are not significantly different, per the author's statistical argument](grade-cutoffs-arbitrary-adjacent-scores.md) — related
- [Pass/fail decisions from simulation and OSCE show substantial consistency (Cohen's kappa = 0.67), and a simulation cut-score of 75 aligns with OSCE and practicum outcomes](simulation-osce-decision-consistency-kappa.md) — related
- [Criterion-referenced coefficients Φ(λ) above 0.95 support pass-or-fail decisions about scenario quality at cut-scores based on borderline scenario means](qassh-cut-score-decision-reliability.md) — related
- [Standard errors of measurement show precision insufficient for most decisions: SEM Δ for SCI is about 0.35 (95% CI ±0.70), making criterion-referenced SCI decisions very difficult to defend](sem-shows-insufficient-precision-fasci.md) — related
- [Students' estimates of the synchronization threshold clustered around reasonable values (0.6–0.75)](kc-estimates-peaked-reasonable-values.md) — related
