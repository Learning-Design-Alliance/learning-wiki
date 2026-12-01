---
type: product
id: map-growth-interim-computer-adaptive-assessment-system
moved_from: [element/cbe-test-models-guidelines-constraints]
title: MAP Growth interim computer adaptive assessment system
description: "NWEA's MAP Growth interim computer-adaptive assessment system delivers variable-length assessments several times a year and uses adaptive item selection and scoring to measure student achievement and growth."
product_kind: assessment
status: review
generated:
  by: "process:sweep-kinds"
  at: 2026-10-10
sources:
  - id: bo-2020
    resource: "https://www.nwea.org/research/publication/comparability-of-map-growth-tests-administered-through-different-technology-and-psychometric-infrastructure-an-engine-evaluation-study-based-on-empirical-data/"
    title: "Bo, E., & Meyer, P. (2020). Comparability of MAP Growth tests administered through different technology and psychometric infrastructure: An engine evaluation study based on empirical data. Portland, OR: NWEA. https://www.nwea.org/research/publication/comparability-of-map-growth-tests-administered-through-different-technology-and-psychometric-infrastructure-an-engine-evaluation-study-based-on-empirical-data/"
    author: "Bo, E., & Meyer, P"
---

# MAP Growth interim computer adaptive assessment system

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 10 claims (8 for, 1 mixed, 1 against) · 3 studies (1 causal, 1 associational, 1 design), `q2` · 1 of 3 report an effect size · 10 claims rest on one study

## Description
NWEA's MAP Growth interim computer-adaptive assessment system delivers variable-length assessments several times a year and uses adaptive item selection and scoring to measure student achievement and growth.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **Enhanced constraint-based engine (CBE) test models with guidelines and constraints for MAP Growth delivery**: The constraint-based engine (CBE), originally built for state summative assessments, was enhanced under Project Altair to deliver variable-length MAP Growth interim assessments multiple times a year. On CBE, "blueprint functionality was extended by defining test models in which both guidelines and constraints are used to optimize the content balance requirements and the maximization of ability score precisions." Guidelines are "nice-to-haves," and constraints are "must-haves." Enhancements included momentary ability estimation, a revised item selection algorithm, and longitudinal item exposure as a guideline rather than a constraint. (Bo et al. (2020))
- **MAP Growth theory of action: interim assessment within a comprehensive assessment system**: The report's organizing framework holds that MAP Growth is one component of a comprehensive assessment system alongside summative and formative assessments (Perie et al., 2009). Its premise is that "when MAP Growth is situated in a comprehensive assessment system and used for its intended purposes" to yield learning information and enable data-informed decisions, "all students learn." The RIT scale is a vertical, equal-interval scale (about 100–350, mean 200, SD 10) that makes scores comparable across terms and grades K–12, so growth can be measured as score differences across time points. Figure 1.1 depicts the components and the validity claims evidenced throughout the report. (MAP Growth Technical Report for 2024–2025 (2026))
- **MAP Growth interim computer adaptive assessment**: MAP Growth is an interim computer adaptive test administered up to four times per year (fall, winter, spring, summer) in Math, Reading, Language Usage, and Science, with Spanish-language Math and Reading tests also available. Scores are reported on the RIT scale, "an equal-interval vertical scale that allows comparison across grades and terms." The adaptive engine tailors item difficulty to student ability while meeting test blueprints, and the platform supports in-school and remote administration with trained proctors, practice tests, and security measures such as lockdown browsers and role-based access. (MAP Growth Technical Report for 2024–2025 (2026))

### Claims
- [The Altair (engine) main effect is not significant for winter RIT scores in either content area, but an Altair-by-sex interaction is significant in Reading only](../claims/altair-effect-null-reading-sex-interaction.md) [+W]
- [CBE shows better engine adaptivity than COLO, especially for extremely low or high achievement students](../claims/cbe-better-adaptivity-extreme-achievers.md) [+W]
- [Item exposure rates are comparable across engines, with most items below 10%, and the CBE Reading item-use rate is lower than COLO's](../claims/cbe-colo-item-exposure-comparable.md) [+W]
- [Marginal reliabilities of MAP Growth winter scores are comparable across engines and all in the 0.90s, with CBE showing slightly higher precision (lower SEM)](../claims/cbe-colo-reliability-comparable-cbe-higher-precision.md) [+W]
- [Test lengths are comparable across engines, but CBE test durations are higher than COLO's in both terms and content areas, more prominently in Reading](../claims/cbe-longer-test-duration-comparable-length.md) [~W]
- [Growth-score differences between CBE and COLO are small, exceeding 0.2 only in Reading Grades K–1 (favoring CBE) and Mathematics Grade 8 (favoring COLO)](../claims/map-growth-cbe-colo-growth-effect-sizes-small.md) [+W]
- [Schools' K-3 growth estimates are likely less valid than grade 3-4 growth estimates but have similar precision](../claims/k3-growth-less-valid-than-grade3-4-similar-precision.md) [-W]
- [MAP Growth's adaptive engine produces better measurement precision across the scale than a same-length fixed-form test](../claims/cat-better-precision-than-fixed-form.md) [+M]
- [MAP Growth score reliability averages about 0.95, with slightly lower values in Science and early grades](../claims/map-growth-reliability-0-95.md) [+M]
- [The Enhanced Item Selection Algorithm prioritizes on-grade items while adapting off-grade to student ability](../claims/eisa-off-grade-adaptation.md) [+M]

## Related Products and Programmes
-

## Key Sources
- Bo, E., & Meyer, P. (2020). Comparability of MAP Growth tests administered through different technology and psychometric infrastructure: An engine evaluation study based on empirical data. Portland, OR: NWEA. https://www.nwea.org/research/publication/comparability-of-map-growth-tests-administered-through-different-technology-and-psychometric-infrastructure-an-engine-evaluation-study-based-on-empirical-data/
<!-- merged 2026-10-10 from elements/cbe-test-models-guidelines-constraints ("Enhanced constraint-based engine (CBE) test models with guidelines and constraints for MAP Growth delivery"), misfiled as a element and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.
- MAP Growth Technical Report for 2024–2025. (2026). HMH Education Company. https://www.nwea.org

# Enhanced constraint-based engine (CBE) test models with guidelines and constraints for MAP Growth delivery

> **Element** · [All elements](index.md)
> **Evidence** · 6 claims (5 for, 1 mixed) · 1 study (1 causal), `q2` · 1 of 1 report an effect size · 6 claims rest on one study

## Description
The constraint-based engine (CBE), originally built for state summative assessments, was enhanced under Project Altair to deliver variable-length MAP Growth interim assessments multiple times a year. On CBE, "blueprint functionality was extended by defining test models in which both guidelines and constraints are used to optimize the content balance requirements and the maximization of ability score precisions." Guidelines are "nice-to-haves," and constraints are "must-haves." Enhancements included momentary ability estimation, a revised item selection algorithm, and longitudinal item exposure as a guideline rather than a constraint.

## Design Implications

### Context
#### Requirements
- Shared item pool and item parameters, student population, online adaptive administration, entry ability values, MLE with fencing rules, and test termination conditions held common with COLO
#### Constraints
- CBE test models were specified to ensure minimum differences from COLO test blueprints, so comparability results reflect near-equivalent blueprint specifications

### Target Learners
- K–8 students taking MAP Growth Reading and Mathematics interim assessments

### Target Learning Goals
- Accurate measurement of student achievement growth in Reading and Mathematics

## Claims

- [The Altair (engine) main effect is not significant for winter RIT scores in either content area, but an Altair-by-sex interaction is significant in Reading only](../claims/altair-effect-null-reading-sex-interaction.md) [+W]
- [CBE shows better engine adaptivity than COLO, especially for extremely low or high achievement students](../claims/cbe-better-adaptivity-extreme-achievers.md) [+W]
- [Item exposure rates are comparable across engines, with most items below 10%, and the CBE Reading item-use rate is lower than COLO's](../claims/cbe-colo-item-exposure-comparable.md) [+W]
- [Marginal reliabilities of MAP Growth winter scores are comparable across engines and all in the 0.90s, with CBE showing slightly higher precision (lower SEM)](../claims/cbe-colo-reliability-comparable-cbe-higher-precision.md) [+W]
- [Test lengths are comparable across engines, but CBE test durations are higher than COLO's in both terms and content areas, more prominently in Reading](../claims/cbe-longer-test-duration-comparable-length.md) [~W]
- [Growth-score differences between CBE and COLO are small, exceeding 0.2 only in Reading Grades K–1 (favoring CBE) and Mathematics Grade 8 (favoring COLO)](../claims/map-growth-cbe-colo-growth-effect-sizes-small.md) [+W]

## Related Elements

- [CBE enhancements for MAP Growth delivery (Project Altair)](../products/project-altair.md)
- [Enhanced CBE simulator in Assessment Integration Management (AIM)](../products/assessment-integration-management-aim.md)
- [NWEA MAP Growth interim assessments](map-growth.md)

## Examples
-

## Key Sources
- Bo, E., & Meyer, P. (2020). Comparability of MAP Growth tests administered through different technology and psychometric infrastructure: An engine evaluation study based on empirical data. Portland, OR: NWEA. https://www.nwea.org/research/publication/comparability-of-map-growth-tests-administered-through-different-technology-and-psychometric-infrastructure-an-engine-evaluation-study-based-on-empirical-data/
-->
