---
type: claim
title: "A 2PL-NRM nested logit IRT model applied to over 7,000 students' FMCE responses yields a unique ak parameter for every incorrect response, enabling a quantitative ranking of incorrect answers"
description: "A 2PL-NRM nested logit IRT model applied to over 7,000 students' FMCE responses yields a unique ak parameter for every incorrect response, enabling a quantitative ranking of incorrect answers"
id: irt-nested-logit-ranks-incorrect-responses
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-18
evidence_strength: moderate
newest_evidence: 2020
source_checked: 2026-12-17
recheck_by: 2023
sources:
  - id: trevor-i-smith-2020
    resource: "https://doi.org/10.1103/physrevphyseducres.16.010107"
    title: "Trevor I. Smith, Kyle J. Louis, Bartholomew J. Ricci, IV, and Nasrine Bendjilali. (2020). Quantitatively ranking incorrect responses to multiple-choice questions using item response theory. Originally published 2019. [doi:10.1103/physrevphyseducres.16.010107](https://doi.org/10.1103/physrevphyseducres.16.010107)"
    author: Trevor I. Smith, Kyle J. Louis, Bartholomew J. Ricci, IV, and Nasrine Bendjilali
    q: 2
    i: "?"
    kind: associational
    rigour: 2
---

# A 2PL-NRM nested logit IRT model applied to over 7,000 students' FMCE responses yields a unique ak parameter for every incorrect response, enabling a quantitative ranking of incorrect answers

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2020 · checked against its sources 2026-12-17 (automated, 1 of 1 entry) · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Applying the 2PL-NRM nested logit model to N = 12,388 FMCE response sets gives every response choice a unique ak value, allowing incorrect responses to be ranked within each question; the authors omit response J ("None of these answers is correct") from the ranking because it is not a well-defined single choice. [→ Trevor I. Smith 2020](#trevor-i-smith-2020)

## Evidence

### Trevor I. Smith 2020

Trevor I. Smith, Kyle J. Louis, Bartholomew J. Ricci, IV, and Nasrine Bendjilali. (2020). Quantitatively ranking incorrect responses to multiple-choice questions using item response theory. Originally published 2019. [doi:10.1103/physrevphyseducres.16.010107](https://doi.org/10.1103/physrevphyseducres.16.010107)

`q2 · i?` · `associational · r2`

Secondary analysis of combined FMCE response sets from four colleges and PhysPort's Data Explorer; the authors state that using the mirt package, "every response choice within each question has a unique ak value". The usable data set was N = 12,388 response sets, sufficient for the 722 necessary parameters.

> "As a result of using the mirt package to apply the 2PL-NRM nested logit model, every response choice within each question has a unique ak value, implying that all answers are meaningfully different from each other."

## Discussion


## Related Claims
- [About 1% of the bootstrap analyses produce anomalous ak parameters about 2–5 units larger, but the authors exclude them and use the main 104,597 analyses](anomalous-irt-parameter-distributions.md) — related
- [On FMCE question 19, the best incorrect answer is a constant positive force graph, and claiming zero force is needed to speed up an object ranks better than choosing a changing-force graph](fmce-q19-incorrect-response-ranking.md) — related
- [Hedges' g thresholds classify ak parameter comparisons: g < 0.5 means responses are equally correct, g ≥ 1.3 means they represent different levels of understanding, and values between are inconclusive](hedges-g-thresholds-ak-comparisons.md) — related
- [Students with above-average latent understanding (theta > 0) are more likely to choose both the correct response and the highest-ranked incorrect response on FMCE questions 14, 18, and 19](high-theta-students-choose-better-incorrect-responses.md) — related
- [On any given FMCE item, roughly a fifth of students switch answers between the two courses, while the majority (82.4% on average) give consistent responses](fmce-item-level-answer-consistency.md) — related
- [NRM analyses without specifying the correct response unambiguously identify the correct response and generally agree with prior 2PL-NRM rankings](nrm-identifies-correct-response-consistent-with-2pl-nrm.md) — related
- [NRM rankings of incorrect responses differ noticeably between independent data sets for most FMCE items](nrm-rankings-inconsistent-across-datasets.md) — related
- [Ranking discrepancies may result from response rates for less commonly chosen responses, whose parameters are more sensitive to individual students](rare-response-rates-explain-ranking-discrepancies.md) — related
- [Some items have incorrect responses ranked consistently highest across analyses that are not the most commonly chosen, suggesting some incorrect responses are better than the most common](consistent-highest-ranked-incorrect-not-most-common.md) — a narrower finding that bears on this claim
