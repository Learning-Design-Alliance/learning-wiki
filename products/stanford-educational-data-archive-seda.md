---
type: product
id: stanford-educational-data-archive-seda
moved_from: [element/seda-district-achievement-growth-dataset, element/seda-district-educational-opportunity-measures]
title: Stanford Educational Data Archive (SEDA)
description: A Stanford Education Data Archive dataset providing district-level estimates of mathematics and ELA achievement and growth for Grades 3–8 across U.S.
product_kind: dataset
status: review
generated:
  by: "process:sweep-kinds"
  at: 2026-10-10
sources:
  - id: megan-kuhfeld-2019
    resource: "https://www.nwea.org/research/publication/validating-the-seda-measures-of-district-educational-opportunities-via-a-common-assessment/"
    title: "Megan Kuhfeld, Thurston Domina, Paul Hanselman. (2019). Validating the SEDA measures of district educational opportunities via a common assessment. AERA Open 5(2). https://www.nwea.org/research/publication/validating-the-seda-measures-of-district-educational-opportunities-via-a-common-assessment/"
    author: Megan Kuhfeld, Thurston Domina, Paul Hanselman
---

# Stanford Educational Data Archive (SEDA)

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 10 claims (7 for, 3 mixed) · 3 studies (2 design, 1 associational), `q2`–`q3` · 1 of 3 report an effect size · 10 claims rest on one study

## Description
A Stanford Education Data Archive dataset providing district-level estimates of mathematics and ELA achievement and growth for Grades 3–8 across U.S. school districts.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **Stanford Educational Data Archive (SEDA) district achievement and growth dataset**: SEDA is described as "the first data set to allow comparisons of district academic achievement and growth from Grades 3 to 8 across the United States, shining a light on the distribution of educational opportunities." It provides district-level achievement and growth estimates in mathematics and ELA for grades 3 through 8, which this study validates against MAP Growth-based estimates. The dataset is used to study the distribution of educational opportunities across US districts. (Megan Kuhfeld et al. (2019))
- **SEDA measures of district educational opportunity**: SEDA is described by the brief as a data resource providing "a unique measure of educational opportunity across the United States". It produces both achievement scores and growth estimates at the district level, and this brief reports validation of those measures against a common assessment. The validation research supports the achievement scores while revealing differences in the growth estimates. (Megan Kuhfeld et al. (2019))
- **NAEP-linked district test score distribution estimates constructed from EDFacts proficiency counts via HETOP models**: An artifact of estimated district-level score means and standard deviations on a common national scale. The authors 'fit heteroskedastic ordered probit (HETOP) models to these district proficiency counts, resulting in estimated district means and variances on a state standardized (zero mean and unit variance) scale', then apply reliability-adjusted linear linking to place each district's distribution on the NAEP scale. (Sean F. Reardon et al. (2021))
- **Stanford Education Data Archive (SEDA) Version 2.1 district test score distribution estimates**: The Stanford Education Data Archive Version 2.1 (SEDA) is a publicly available database of district-level test score distribution estimates that the article uses to test pooled model assumptions. "SEDA contains estimated mathematics and English/Language Arts (ELA) Grade 3 through 8 test score means and standard deviations for nearly every U.S. public school district in the 2008–2009 through 2014–2015 school years." Its estimates come from partially-constrained HETOP models fit to aggregate proficiency counts. (Shear et al. (2021))

### Claims
- [Discrepancies between SEDA and MAP Growth ELA growth estimates are slightly more pronounced in high-socioeconomic-status districts](../claims/seda-ela-discrepancy-larger-high-ses-districts.md) [~W]
- [Small systematic discrepancies imply SEDA growth estimates may not generalize to MAP Growth-based estimates in some states](../claims/seda-growth-generalization-limited-some-states.md) [~W]
- [SEDA and MAP Growth district growth estimates in ELA correlate at .82 (precision-adjusted)](../claims/seda-map-growth-ela-growth-correlation-082.md) [+W]
- [SEDA growth estimates show a high degree of congruence with MAP Growth-based estimates overall](../claims/seda-map-growth-high-overall-congruence.md) [+W]
- [SEDA and MAP Growth district growth estimates in mathematics correlate at .90 (precision-adjusted)](../claims/seda-map-growth-math-growth-correlation-090.md) [+W]
- [Validation research via a common assessment supports SEDA achievement scores](../claims/common-assessment-supports-seda-achievement-scores.md) [+W]
- [SEDA growth estimates show differences from common-assessment-based estimates](../claims/seda-growth-estimates-show-differences.md) [~W]
- [State-test district means linked to the NAEP scale recover NAEP TUDA district means with a precision-adjusted correlation of .95 and a small positive bias of roughly .05 standard deviation units](../claims/naep-linked-district-means-recover-tuda-means.md) [+M]
- [Linked district means correlate more strongly with NWEA MAP district means (.93) than unlinked HETOP estimates do (.87)](../claims/linked-district-means-map-correlation-93.md) [+M]
- [In SEDA district data, on average about 65% (ELA) and 64% (Math) of variance in log standard deviation estimates is between rather than within districts](../claims/seda-log-sd-variance-65-percent-between-districts.md) [+M]

## Related Products and Programmes

- [The Opportunity Atlas](the-opportunity-atlas.md)

## Key Sources
- Megan Kuhfeld, Thurston Domina, Paul Hanselman. (2019). Validating the SEDA measures of district educational opportunities via a common assessment. AERA Open 5(2). https://www.nwea.org/research/publication/validating-the-seda-measures-of-district-educational-opportunities-via-a-common-assessment/
- Megan Kuhfeld, Thurston Domina, Paul Hanselman. (2019). Validating the SEDA measures of district educational opportunities via a common assessment. NWEA Research brief. https://www.nwea.org/research/publication/validating-the-seda-measures-of-district-educational-opportunities-via-a-common-assessment-brief/
<!-- merged 2026-10-10 from elements/seda-district-achievement-growth-dataset ("Stanford Educational Data Archive (SEDA) district achievement and growth dataset"), misfiled as a element and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.
- Megan Kuhfeld, Thurston Domina, Paul Hanselman. (2019). Validating the SEDA measures of district educational opportunities via a common assessment. NWEA Research brief. https://www.nwea.org/research/publication/validating-the-seda-measures-of-district-educational-opportunities-via-a-common-assessment-brief/
- Sean F. Reardon, Demetra Kalogrides, and Andrew D. Ho. (2021). Validation Methods for Aggregate-Level Test Scale Linking: A Case Study Mapping School District Test Score Distributions to a Common Scale. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998619874089
- Shear, B. R., & Reardon, S. F. (2021). Using Pooled Heteroskedastic Ordered Probit Models to Improve Small-Sample Estimates of Latent Test Score Distributions. Journal of Educational and Behavioral Statistics. https://doi.org/10.3102/1076998620922919

# Stanford Educational Data Archive (SEDA) district achievement and growth dataset

> **Element** · [All elements](index.md)
> **Evidence** · 5 claims (3 for, 2 mixed) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 5 claims rest on one study

## Description
SEDA is described as "the first data set to allow comparisons of district academic achievement and growth from Grades 3 to 8 across the United States, shining a light on the distribution of educational opportunities." It provides district-level achievement and growth estimates in mathematics and ELA for grades 3 through 8, which this study validates against MAP Growth-based estimates. The dataset is used to study the distribution of educational opportunities across US districts.

## Design Implications

### Context
#### Requirements
- Requires district-level assessment data from which achievement and growth estimates in math and ELA can be derived for grades 3 to 8
#### Constraints
- Growth estimates may not generalize to estimates obtained through other assessments such as MAP Growth in some states

### Target Learners
- Students in grades 3 to 8 across United States school districts

### Target Learning Goals
- Measuring district academic achievement and growth to illuminate the distribution of educational opportunities

## Claims

- [Discrepancies between SEDA and MAP Growth ELA growth estimates are slightly more pronounced in high-socioeconomic-status districts](../claims/seda-ela-discrepancy-larger-high-ses-districts.md) [~W]
- [Small systematic discrepancies imply SEDA growth estimates may not generalize to MAP Growth-based estimates in some states](../claims/seda-growth-generalization-limited-some-states.md) [~W]
- [SEDA and MAP Growth district growth estimates in ELA correlate at .82 (precision-adjusted)](../claims/seda-map-growth-ela-growth-correlation-082.md) [+W]
- [SEDA growth estimates show a high degree of congruence with MAP Growth-based estimates overall](../claims/seda-map-growth-high-overall-congruence.md) [+W]
- [SEDA and MAP Growth district growth estimates in mathematics correlate at .90 (precision-adjusted)](../claims/seda-map-growth-math-growth-correlation-090.md) [+W]

## Related Elements

- [NWEA MAP Growth vertically scaled assessment as a common comparison measure](../products/map-growth.md)
- [SEDA measures of district educational opportunity](stanford-educational-data-archive-seda.md)

## Examples

- [Validate district-level opportunity measures against a common assessment](../strategies/validate-opportunity-measures-via-common-assessment.md)

## Key Sources
- Megan Kuhfeld, Thurston Domina, Paul Hanselman. (2019). Validating the SEDA measures of district educational opportunities via a common assessment. AERA Open 5(2). https://www.nwea.org/research/publication/validating-the-seda-measures-of-district-educational-opportunities-via-a-common-assessment/
-->

<!-- merged 2026-10-10 from elements/seda-district-educational-opportunity-measures ("SEDA measures of district educational opportunity"), misfiled as a element and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.

# SEDA measures of district educational opportunity

> **Element** · [All elements](index.md)
> **Evidence** · 7 claims (4 for, 3 mixed) · 1 study (1 associational), `q3` · 0 of 1 report an effect size · 7 claims rest on one study

## Description
SEDA is described by the brief as a data resource providing "a unique measure of educational opportunity across the United States". It produces both achievement scores and growth estimates at the district level, and this brief reports validation of those measures against a common assessment. The validation research supports the achievement scores while revealing differences in the growth estimates.

## Design Implications

### Context
#### Requirements
- Validation against a common assessment is used to check the measures, per the brief's title
#### Constraints
- The brief notes differences in growth estimates, indicating the growth measures are less settled than the achievement scores

### Target Learners
- K-12 students across United States school districts

### Target Learning Goals
- District-level educational opportunity and achievement growth measurement

## Claims

- [Validation research via a common assessment supports SEDA achievement scores](../claims/common-assessment-supports-seda-achievement-scores.md) [+W]
- [SEDA growth estimates show differences from common-assessment-based estimates](../claims/seda-growth-estimates-show-differences.md) [~W]
- [SEDA and MAP Growth district growth estimates in mathematics correlate at .90 (precision-adjusted)](../claims/seda-map-growth-math-growth-correlation-090.md) [+W]
- [SEDA and MAP Growth district growth estimates in ELA correlate at .82 (precision-adjusted)](../claims/seda-map-growth-ela-growth-correlation-082.md) [+W]
- [Small systematic discrepancies imply SEDA growth estimates may not generalize to MAP Growth-based estimates in some states](../claims/seda-growth-generalization-limited-some-states.md) [~W]
- [Discrepancies between SEDA and MAP Growth ELA growth estimates are slightly more pronounced in high-socioeconomic-status districts](../claims/seda-ela-discrepancy-larger-high-ses-districts.md) [~W]
- [SEDA growth estimates show a high degree of congruence with MAP Growth-based estimates overall](../claims/seda-map-growth-high-overall-congruence.md) [+W]

## Related Elements

- [Stanford Educational Data Archive (SEDA) district achievement and growth dataset](../products/stanford-educational-data-archive-seda.md)
- [NWEA MAP Growth vertically scaled assessment as a common comparison measure](../products/map-growth.md)

## Examples

- [Validate district-level opportunity measures against a common assessment](../strategies/validate-opportunity-measures-via-common-assessment.md)

## Key Sources
- Megan Kuhfeld, Thurston Domina, Paul Hanselman. (2019). Validating the SEDA measures of district educational opportunities via a common assessment. NWEA Research brief. https://www.nwea.org/research/publication/validating-the-seda-measures-of-district-educational-opportunities-via-a-common-assessment-brief/
-->
