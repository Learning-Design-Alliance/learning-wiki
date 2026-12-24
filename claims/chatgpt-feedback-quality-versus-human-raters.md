---
type: claim
title: Trained human evaluators provided higher-quality formative feedback than ChatGPT on four of five components, while ChatGPT outperformed humans on criteria-based feedback
description: Trained human evaluators provided higher-quality formative feedback than ChatGPT on four of five components, while ChatGPT outperformed humans on criteria-based feedback
id: chatgpt-feedback-quality-versus-human-raters
aliases: [human-raters-outperform-chatgpt-feedback-quality]
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-15
evidence_strength: moderate
newest_evidence: 2024
source_checked: 2026-12-22
recheck_by: 2027
sources:
  - id: steiss-2023
    resource: "https://doi.org/10.35542/osf.io/ty3em"
    title: "Steiss, Jacob; Tate, Tamara; Graham, Steve; Cruz, Jazmin; Hebert, Michael; Wang, Jiali; Moon, Youngsun; Tseng, Waverly; Warschauer, Mark. (2023). Comparing the Quality of Human and ChatGPT Feedback on Students' Writing. https://eric.ed.gov/?q=Comparing+the+Quality+of+Human+and+ChatGPT+Feedback+on+Students+Writing [doi:10.35542/osf.io/ty3em](https://doi.org/10.35542/osf.io/ty3em)"
    author: Steiss, Jacob; Tate, Tamara; Graham, Steve; Cruz, Jazmin; Hebert, Michael; Wang, Jiali; Moon, Youngsun; Tseng, Waverly; Warschauer, Mark
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: mark-feng-teng-2024
    resource: "https://doi.org/10.58304/ijts.20240304"
    title: "Mark Feng Teng. (2024). A Systematic Review of ChatGPT for English as a Foreign Language Writing: Opportunities, Challenges, and Recommendations. International Journal of TESOL Studies, 6(3), 36-57. https://doi.org/10.58304/ijts.20240304"
    author: Mark Feng Teng
    q: 2
    i: "?"
    kind: review
    rigour: 2
---

# Trained human evaluators provided higher-quality formative feedback than ChatGPT on four of five components, while ChatGPT outperformed humans on criteria-based feedback

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r2`, 1 review `r2` · `q2`–`q3`
> **Currency** · newest study 2024 · checked against its sources 2026-12-22 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2027: tool and model accuracy changes quickly

## Subclaims

`q3 i?` Human feedback scored higher than AI feedback on clarity of directions, accuracy, prioritization of essential features, and supportive tone (all p < .001), but AI feedback scored higher on criteria-based feedback (3.64 vs 3.40, p = .03). [→ Steiss 2023](#steiss-2023)

`q2 i?` In Steiss et al.'s (2024) comparison, human raters were better at providing high-quality feedback in all categories other than criteria-based, with differences varying by essay quality. [→ Mark Feng Teng 2024](#mark-feng-teng-2024)

## Evidence

### Steiss 2023

Steiss, Jacob; Tate, Tamara; Graham, Steve; Cruz, Jazmin; Hebert, Michael; Wang, Jiali; Moon, Youngsun; Tseng, Waverly; Warschauer, Mark. (2023). Comparing the Quality of Human and ChatGPT Feedback on Students' Writing. https://eric.ed.gov/?q=Comparing+the+Quality+of+Human+and+ChatGPT+Feedback+on+Students+Writing [doi:10.35542/osf.io/ty3em](https://doi.org/10.35542/osf.io/ty3em)

`q3 · i?` · `causal · r2`

One-way ANOVA comparing coded ratings of human and ChatGPT feedback (presented in random order, though the authors note it was apparent which feedback was ChatGPT's, so raters were not truly blind) on the same 198 secondary history essays. Human raters won four components; "AI outperformed human evaluators by .24 points on average (p = .03)" on criteria-based.

> "We find that human feedback is better than AI feedback in every category except criteria-based, where AI outperformed human evaluators by .24 points on average (p = .03)."

### Mark Feng Teng 2024

Mark Feng Teng. (2024). A Systematic Review of ChatGPT for English as a Foreign Language Writing: Opportunities, Challenges, and Recommendations. International Journal of TESOL Studies, 6(3), 36-57. https://doi.org/10.58304/ijts.20240304

`q2 · i?` · `review · r2`

The review reports, from Steiss et al. (2024), a study comparing the quality of human and ChatGPT formative feedback on students' writing, finding "Human raters were better at providing high-quality feedback" except on criteria-based feedback. No effect size is printed.

> "Human raters were better at providing high-quality feedback to students in all categories other than criteria-based. AI and humans showed differences in feedback quality based on essay quality."

## Studies bearing on this claim

<!-- synthesis:start -->
*Are answers and feedback from a knowledgeable person rated better than an AI's?* This table gathers the studies behind this claim and the 3 narrower claims that bear on it: **3 distinct studies** (2 causal, 1 review), `q2`–`q3`, 0 of 3 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Steiss 2023](https://doi.org/10.35542/osf.io/ty3em) | q3 · causal · r2 | i? | this claim; [Differences between human and ChatGPT feedback quality were small, with means within one p](small-effect-sizes-human-ai-feedback-differences.md) (qualifies) |
| [Mark Feng Teng 2024](https://doi.org/10.58304/ijts.20240304) | q2 · review · r2 | i? | this claim |
| [M. Said Doğru & Emily K. Faulconer 2026](https://doi.org/10.1007/s11165-025-10271-z) | q2 · causal · r1 | i? | [SMEs and students rated human TA responses higher than ChatGPT's on instructor voice, unde](human-tas-stronger-teaching-effectiveness-than-chatgpt.md) (supports); [Students rated human TA responses more favorably overall but preferred ChatGPT responses 4](students-prefer-human-ta-responses-but-40-percent-prefer-chatgpt.md) (qualifies) |
<!-- synthesis:end -->

## Discussion



## Related Claims

- [Human evaluators' prioritization of essential features was significantly better for low-quality essays than for average- and high-scoring essays](human-prioritization-varies-by-essay-quality.md) — a narrower finding that bears on this claim
- [ChatGPT feedback quality varied by essay quality: accuracy declined as essay quality rose, prioritization was best for average essays, and supportive tone was lowest for low-quality essays](ai-feedback-quality-varies-by-essay-quality.md) — related
- [Differences between human and ChatGPT feedback quality were small, with means within one point and partial eta-squared ranging from .01 to .12](small-effect-sizes-human-ai-feedback-differences.md) — related
- [Peers outperformed ChatGPT in identifying problems within essays](peers-better-problem-identification-feedback.md) — related
- [Students rate human-generated feedback as superior to AI-generated feedback in quality, helpfulness, and clarity, and as more likely to be acted upon](human-feedback-rated-superior-to-ai-feedback.md) — related
