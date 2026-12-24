---
type: claim
title: Learners in all three assistance conditions improved significantly from pre-test to post-test, with no detectable difference in adjusted post-test scores between conditions
description: Learners in all three assistance conditions improved significantly from pre-test to post-test, with no detectable difference in adjusted post-test scores between conditions
id: equal-learning-gains-across-visual-proactive-tutoring-conditions
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
sources:
  - id: nachiket-kotalwar-2026
    resource: "https://doi.org/10.48550/arXiv.2610.26411"
    title: "Nachiket Kotalwar, Conrad Borchers, Shubham Gandhi, Partha Sarathi Purkayastha, David Yaron, Carolyn P. Rosé. (2026). Exploring Visual Access and Proactive AI Tutoring for Handwritten Mathematics. [doi:10.48550/arXiv.2610.26411](https://doi.org/10.48550/arXiv.2610.26411)"
    author: Nachiket Kotalwar, Conrad Borchers, Shubham Gandhi, Partha Sarathi Purkayastha, David Yaron, Carolyn P. Rosé
    q: 3
    i: 2
    kind: causal
    rigour: 2
  - id: nachiket-kotalwar-2026-2
    resource: "https://doi.org/10.48550/arXiv.2610.26411"
    title: "Nachiket Kotalwar, Conrad Borchers, Shubham Gandhi, Partha Sarathi Purkayastha, David Yaron, Carolyn P. Rosé. (2026). Exploring Visual Access and Proactive AI Tutoring for Handwritten Mathematics. [doi:10.48550/arXiv.2610.26411](https://doi.org/10.48550/arXiv.2610.26411)"
    author: Nachiket Kotalwar, Conrad Borchers, Shubham Gandhi, Partha Sarathi Purkayastha, David Yaron, Carolyn P. Rosé
    q: 3
    i: "?"
    kind: causal
    rigour: 2
---

# Learners in all three assistance conditions improved significantly from pre-test to post-test, with no detectable difference in adjusted post-test scores between conditions

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q3` · `i2` medium
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q3 i2` Across the whole sample, scores rose from 3.3 to 4.6 of nine, a significant increase of moderate size (d = 0.63), and every condition improved. [→ Nachiket Kotalwar 2026](#nachiket-kotalwar-2026)
`q3 i?` Adjusting for pre-test score, no condition difference was detected in adjusted post-test scores (F(2,113)=1.18, p=.310). [→ Nachiket Kotalwar 2026 (2)](#nachiket-kotalwar-2026-2)

## Evidence

### Nachiket Kotalwar 2026

Nachiket Kotalwar, Conrad Borchers, Shubham Gandhi, Partha Sarathi Purkayastha, David Yaron, Carolyn P. Rosé. (2026). Exploring Visual Access and Proactive AI Tutoring for Handwritten Mathematics. [doi:10.48550/arXiv.2610.26411](https://doi.org/10.48550/arXiv.2610.26411)

`q3 · i2` · `causal · r2`

Randomized online study of 117 adults solving calculus problems with AI tutoring, pre-to-post paired t-test on the whole sample: paired t(116)=6.85, p<.001, d=0.63. The article reports "a significant increase of moderate size".

> "Across the whole sample, scores rose from 3.3 to 4.6 of nine, a significant increase of moderate size, and every condition improved (Table 4)."

### Nachiket Kotalwar 2026 (2)

Nachiket Kotalwar, Conrad Borchers, Shubham Gandhi, Partha Sarathi Purkayastha, David Yaron, Carolyn P. Rosé. (2026). Exploring Visual Access and Proactive AI Tutoring for Handwritten Mathematics. [doi:10.48550/arXiv.2610.26411](https://doi.org/10.48550/arXiv.2610.26411)

`q3 · i?` · `causal · r2`

ANCOVA with continuous pre-test covariate and robust standard errors compared adjusted post-test scores across the three conditions; the largest adjusted difference (0.66 points, Visual-Proactive vs. Visual-Reactive) had an interval including zero.

> "Condition (robust): 𝐹(2,113)=1.18, 𝑝=.310; partial 𝜂2=.022."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does a tutor that steps in unasked produce more learning than one that waits to be asked?* This table gathers the studies behind this claim and the 3 narrower claims that bear on it: **4 distinct studies** (3 causal, 1 review), `q2`–`q3`, 3 of 4 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Nachiket Kotalwar 2026](https://doi.org/10.48550/arxiv.2610.26411) | q3 · causal · r2 | i2; i? | this claim |
| [Ashish Gurung 2026](https://doi.org/10.48550/arxiv.2605.11155) | q2 · causal · r2 | i? | [At the median cutoff, proactive and reactive tutoring show no significant difference in MA](didc-cutoff-null-proactive-benefit-increases-below-cutoff.md) (supports) |
| [Kim 2006](https://doi.org/10.1007/s11423-006-8805-z) | q3 · causal · r2 | i2 | [A proactive PAL improves learners' recall of the agent's ideas more than a responsive PAL ](proactive-pal-improves-recall.md) (counts against) |
| [VanLehn 2015](https://doi.org/10.1007/s40593-015-0067-7) | q2 · review · r2 | i2 | [Unsolicited hints and meta-hints raised first-attempt correctness by d=0.682 and problem c](unsolicited-meta-hints-effect-sizes.md) (counts against) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [Paired pre-post comparison of the whole sample showed a statistically significant increase in clinical decision-making scores (P < 0.001).](atls-prepost-paired-t-significant-increase-overall.md) — related
- [AI-assisted training did not significantly improve undergraduate dental students' diagnostic scores for proximal caries extension compared with conventional radiology training](ai-training-no-gain-dental-caries-diagnostic-scores.md) — related
