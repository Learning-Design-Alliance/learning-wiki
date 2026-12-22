---
type: claim
title: In model simulations, recommended course sets are predicted to satisfy significantly more soft skill targets than the courses students actually took
description: In model simulations, recommended course sets are predicted to satisfy significantly more soft skill targets than the courses students actually took
id: recommendations-satisfy-more-soft-skill-targets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-28
evidence_strength: moderate
newest_evidence: 2025
source_checked: 2026-12-22
sources:
  - id: luis-alberto-pinos-ullauri-2025
    resource: "https://doi.org/10.1007/s40593-025-00463-z"
    title: "Luis Alberto Pinos Ullauri, Alexis Lebis, Abir Karami, Mathieu Vermeulen, Anthony Fleury, Wim Van den Noortgate. (2025). A Recommender System of Postgraduate Courses Based on Soft Skills: A Psychometric-inspired Approach. Int J Artif Intell Educ 35. https://doi.org/10.1007/s40593-025-00463-z"
    author: Luis Alberto Pinos Ullauri, Alexis Lebis, Abir Karami, Mathieu Vermeulen, Anthony Fleury, Wim Van den Noortgate
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# In model simulations, recommended course sets are predicted to satisfy significantly more soft skill targets than the courses students actually took

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2025 · checked against its sources 2026-12-22 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q2 i?` The average difference in the number of soft skill targets the model predicts satisfied between recommendations and actual courses is positive at all times, ranging from 1.81 to 3.76 in the compensatory condition, and is statistically significant for all cases (paired t-tests, p < 0.001). [→ Luis Alberto Pinos Ullauri 2025](#luis-alberto-pinos-ullauri-2025)

## Evidence

### Luis Alberto Pinos Ullauri 2025

Luis Alberto Pinos Ullauri, Alexis Lebis, Abir Karami, Mathieu Vermeulen, Anthony Fleury, Wim Van den Noortgate. (2025). A Recommender System of Postgraduate Courses Based on Soft Skills: A Psychometric-inspired Approach. Int J Artif Intell Educ 35. https://doi.org/10.1007/s40593-025-00463-z

`q2 · i?` · `design · r2`

Results analysis of satisfied-target differences in Table 7, tested with paired t-tests (***p < 0.001 noted in the table). The article states "the recommendations helped satisfy more targets than the actual courses the students took". The difference measures whether targets were reached, not by how much. Both sides are predictions from the psychometric model: no student took the recommended courses, so the result is modelled target satisfaction, not observed skill gains.

> "This difference ranges from 1.81 up until 3.76 in Compensatory and is also statistically significant for all cases. This means that, on average, the recommendations helped satisfy more targets than the actual courses the students took."

## Discussion


## Related Claims
- [Across all score functions and aggregation types, recommended course sets have on average higher fitness than the courses students actually took](recommendations-higher-fitness-than-actual-courses.md) — related
- [Brute-force search over all possible course sets is computationally infeasible for specialisations with large course catalogues](brute-force-course-set-search-infeasible.md) — related
- [Knowledge decay can be compensated with a thoughtful sequence of courses](decay-compensated-by-sequencing.md) — related
- [Fitness increases vary across the 10 soft skills, with some skills showing small negative increases under compensatory aggregation](fitness-increases-vary-across-soft-skills.md) — related
