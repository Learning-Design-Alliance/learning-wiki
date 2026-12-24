---
type: claim
title: Being among the youngest in a school grade lowers the chance of being on a university-preparatory track and of entering a four-year college
description: In British Columbia administrative data and the US NELS survey, students born just before the school-entry cut-off were less often university-bound at the end of high school and less often enrolled in a four-year college than the oldest in their grade
id: relative-age-lowers-university-track-and-college-entry
status: review
generated:
  by: "process:article-ingest"
  at: 2026-12-09
evidence_strength: moderate
newest_evidence: 2006
sources:
  - id: bedard-dhuey-2006
    resource: "https://doi.org/10.1162/qjec.121.4.1437"
    title: "Bedard, K., & Dhuey, E. (2006). The persistence of early childhood maturity: International evidence of long-run age effects. *Quarterly Journal of Economics, 121*(4), 1437–1472. [doi:10.1162/qjec.121.4.1437](https://doi.org/10.1162/qjec.121.4.1437)"
    author: "Bedard, K., & Dhuey, E."
    q: 2
    i: "?"
    n: 106,917 British Columbia students; US NELS 10,200 and 7,644
    kind: causal
    rigour: 2
---

# Being among the youngest in a school grade lowers the chance of being on a university-preparatory track and of entering a four-year college

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2` · n=106,917 British Columbia students; US NELS 10,200 and 7,644
> **Currency** · newest study 2006 · not yet checked against its sources · not reviewed by a person

Relative age here is a student's birth month relative to the school-entry cut-off, so the comparison is between the oldest and youngest children of one school cohort.

## Subclaims

`q2 i?` In British Columbia, students born in the first month after the January 1 cut-off were 1.8 percentage points more likely to be university-bound by the end of high school than those born in the last month (18% of students were), a 9.8% relative difference. [→ Bedard Dhuey 2006](#bedard-dhuey-2006)

`q2 i?` In the United States (NELS), the oldest in their cohort were 4.6 percentage points (7.7%) more likely than the youngest to have taken the SAT or ACT by grade 12 and 4.6 percentage points (11.6%) more likely to have enrolled in an accredited four-year college within about two years of on-time graduation. [→ Bedard Dhuey 2006](#bedard-dhuey-2006)

## Evidence

### Bedard Dhuey 2006

Bedard, K., & Dhuey, E. (2006). The persistence of early childhood maturity: International evidence of long-run age effects. *Quarterly Journal of Economics, 121*(4), 1437–1472. [doi:10.1162/qjec.121.4.1437](https://doi.org/10.1162/qjec.121.4.1437)

`q2 · peer-reviewed natural experiment (instrumental variables)` · `i? · no standardised effect size; differences reported in percentage points` · `n=106,917 British Columbia students; US NELS 10,200 and 7,644` · `causal · r2`

*The numbers here were read from the authors' February 2006 manuscript, not the typeset QJE article; page numbers are the manuscript PDF's (35 pages), and the published tables may differ.* The authors used birth month relative to the school-entry cut-off as a source of variation in relative age that parents and schools do not choose (Section 6, pp. 19–23; Table 6, p. 33). In British Columbia they followed every public-school student entering grade 9 for the first time in 1996–1998 for five years, with school fixed effects, and counted a student as university-bound if they reached grade 12, graduated within five years and averaged 75% or more over at least four provincially examined courses, the authors' approximation of flagship-university admission, not a formal rule. The reduced-form estimate was 0.0016 per month of relative age (SE 0.0003), 1.8 percentage points or 9.8% between oldest and youngest; the within-grade (IV) estimate put the oldest 12.8% ahead. An alternative definition based on provincial exams alone gave 0.0013 (SE 0.0003). In the US NELS (waves of 1992 and 1994, with school fixed effects and family-background controls), the reduced-form estimates were 0.0042 per month for taking the SAT or ACT (SE 0.0016; 60% had) and 0.0042 for four-year college enrolment (SE 0.0017; 40% had enrolled); IV estimates put the oldest 11.1 and 10.7 percentage points ahead. The British Columbia data excluded Aboriginal, ESL and disabled students and cannot follow students who leave the province's schools; the authors assume moving away is unrelated to birth month.

## Discussion

These are the two jurisdictions where the authors could find birth dates linked to university-track and college outcomes, so the long-run part of the study rests on one Canadian province and one US cohort. They read the result, together with the grade-4 and grade-8 test-score gaps in the same paper, as early maturity differences carried forward by how schools group and advance students; that mechanism is argued, not tested. They also note that in the United States about 5% of children start kindergarten a year late, 77% of those deferrals are of children born in the last relative quarter, and 30% of those children are from the top socioeconomic quarter, which leaves lower-income children overrepresented among the youngest in a grade (p. 24).

## Learner Variables
- [Age and Developmental Stage](../learner-variables/age-and-developmental-stage.md) — predictor: learners who differ on it differ in outcomes

## Related Claims
- [Children who are among the youngest in their school grade score lower in mathematics and science at grades 4 and 8 across OECD countries, and the gap shrinks but persists](relative-age-lowers-maths-science-scores-grades-4-8.md) — related: the same study's earlier outcomes
- [A relationship exists between students' relative age among their peers and their probability of disability classification](relative-age-relates-disability-classification.md) — related
- [Birth month is a significant predictor of retention at all grades, but its connection with achievement is substantial only in the lower primary grades](birth-month-predicts-retention-all-grades.md) — related
- [Selection into vocational education is mostly unrelated to relative age at school entry, being significant in only two of seven countries (Italy and former Yugoslavia)](vocational-track-selection-unrelated-to-relative-age.md) — related
