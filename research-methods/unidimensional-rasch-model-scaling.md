---
type: research-method
id: unidimensional-rasch-model-scaling
moved_from: [theory/rasch-unidimensional-scaling-rit-map]
title: Unidimensional Rasch model scaling
description: All MAP tests assume a single latent achievement factor and are scaled on the unidimensional Rasch model with the RIT scale, linearly transformed from logits (RIT = logit x 10 + 200).
status: review
generated:
  by: "process:sweep-kinds"
  at: 2026-10-10
sources:
  - id: shudong-wang-2013
    resource: "https://doi.org/10.5539/jedp.v3n1p88"
    title: "Shudong Wang, Marty McCall, Hong Jiao, & Gregg Harris. (2013). Construct Validity and Measurement Invariance of Computerized Adaptive Testing: Application to Measures of Academic Progress (MAP) Using Confirmatory Factor Analysis. Journal of Educational and Developmental Psychology, 3(1). https://doi.org/10.5539/jedp.v3n1p88"
    author: "Shudong Wang, Marty McCall, Hong Jiao, & Gregg Harris"
---

# Unidimensional Rasch model scaling

> **Research Method** · [All research methods](index.md)
> **Evidence** · 12 claims (9 for, 3 mixed) · 8 studies (4 associational, 3 design, 1 causal), `q2`–`q3` · 1 of 8 report an effect size · 12 claims rest on one study

## Description
All MAP tests assume a single latent achievement factor and are scaled on the unidimensional Rasch model with the RIT scale, linearly transformed from logits (RIT = logit x 10 + 200). The article's stated rationale is that "Rasch model has unique properties over other models", including sufficiency, separability, specific objectivity, and latent additivity, and that the model preserves the interpretability of the construct map and item order across the person-location range.

## Accounts
<!-- How each source describes or uses the method -->
- **Unidimensional Rasch model scaling of MAP scores on the RIT scale**: All MAP tests assume a single latent achievement factor and are scaled on the unidimensional Rasch model with the RIT scale, linearly transformed from logits (RIT = logit x 10 + 200). The article's stated rationale is that "Rasch model has unique properties over other models", including sufficiency, separability, specific objectivity, and latent additivity, and that the model preserves the interpretability of the construct map and item order across the person-location range. (Shudong Wang et al. (2013))
- **Item response theory using a Rasch model for evaluating ultrasound competency assessment**: The article applies item response theory using a 1-parameter Rasch model to estimate item difficulty and student ability in a practical ultrasound assessment. The authors state that "The application of the 1-parameter Rasch model proved to be a robust methodological choice for this cohort (n=68); its mathematical parsimony allowed for stable and reliable estimates of item difficulty and student proficiency even in samples of modest size." The framework requires assumptions of unidimensionality, local independence, and parameter invariance. (Fernández-Carnero Samuel et al. (2026))
- **Rasch Learning Gain: a psychometric benchmark for estimating learning gain**: Rasch Learning Gain is defined as the difference between estimated posttest and pretest latent abilities (RLG=(θpost−θpre)) on the Rasch measurement scale, serving as an estimate of individual learning gain across an instructional intervention. The article applied the dichotomous 1-parameter logistic Rasch model with conditional maximum likelihood estimation for item parameters and maximum likelihood estimation for person abilities. Because the Rasch model allows estimation of individual students' abilities independently of the specific test items used, it is widely applied in educational measurement and medical education research, and served as the benchmark method in this study. (Rauf A et al. (2026))
- **Instructors of small-enrollment specialty courses can calibrate an item bank with Rasch analysis on fewer than 100 students, writing items across Bloom's taxonomy levels to obtain calibrated subscales**: The article offers its development process as a reusable recipe: "Any team of instructors teaching a small size specialty course could follow the recipe described in this paper for calibrating a bank of items on a sample smaller than 100 students." Writing items dedicated to different Bloom's levels "leads to subsets of calibrated Rasch scales," and a summary chart tracks incorrect answers to distinguish missing knowledge at Remember/Understand levels from lack of training with multi-step higher-level processes. (Emanuela Ene et al. (2013))
- **Rasch model (1PL IRT) calibration with specific objectivity separates item difficulty from the person population, enabling concept-inventory scaling with small samples**: The article adopts the Rasch model, in which the probability of answering a dichotomous item depends on person ability and item difficulty, estimated by conditional maximum likelihood so item calibration is independent of the person distribution. Items calibrated to be invariant across samples have "the specific objectivity of a yardstick," ordering item difficulty independently of test takers and person ability independently of items chosen. The authors use it because it "does not require large sample size," fitting specialty courses with few test takers. (Emanuela Ene et al. (2013))
- **Rasch-model-based definition of MC question difficulty as a cohort-independent score from human response distributions**: The article defines MC question difficulty following the dichotomous Rasch model, under which "the Rasch difficulty estimates are cohort independent". Difficulty is indicated by the distribution of performance of a cohort of human test takers: an easy question shows a sharp distribution about the correct option, a hard question spreads probability mass across distractors. This definition underpins the difficulty scores used for ranking evaluation. (Vatsal Raina (2024))
- **Rasch model and specific objectivity as a principles-first measurement framework**: A principles-first measurement framework, mathematically equivalent to the 1PL IRT model but derived from metrological axioms rather than fitted to data. It rests on specific objectivity: 'a comparison between two students should be independent of the specific items used, and a comparison between two items should be independent of the specific students.' The authors adopt it as the QCCS analysis framework, arguing that an instrument exhibiting strong fit yields person and item parameter estimates that are mathematically decoupled and located on an invariant interval scale. (Josephine C. Meyer et al. (2026))
- **Rasch item response theory model for dichotomous items, represented as a directed acyclic graph, structures inference about overall proficiency**: Example 2 uses the Rasch model as a concrete probability-based assessment structure: "The Raschmodel for dichotomous test items is used to structure inference aboutstudents' overall level of proficiency in a specified domain of test items." Item responses are conditionally independent given a proficiency parameter and item difficulties, and the relationships are depicted as a directed acyclic graph supporting both deductive inference from proficiency to expected responses and Bayesian inductive inference in the reverse direction. (Mislevy (1995))

### Claims
- [A one-factor unidimensional model is the most reasonable fit for MAP computerized adaptive Reading and Mathematics tests across grades, terms, and ten states, though Michigan Mathematics misses the RMSEA criterion](../claims/map-cat-unidimensional-factor-structure.md) [+M]
- [Item calibration results from Pychometrik and the existing tool are mostly comparable across 1,180 AGC-calibrated MAP Growth items, with average RIT differences ranging from 0.33 (mathematics) to 0.91 (science)](../claims/pychometrik-existing-tool-comparable-calibration-real-data.md) [+W]
- [Average on-grade and all-grade item difficulty estimates differ by less than 0.1 logit for MAP Growth items](../claims/map-growth-ongrade-allgrade-mean-difference-under-01-logit.md) [+W]
- [Rescoring with new item parameters changed average ability estimates negligibly, with new and original scores correlated above 0.99](../claims/drift-impact-ability-estimates-negligible.md) [+W]
- [For items aligned to multiple target grades, difficulty estimates from different on-grade calibration samples differ negligibly, at most 0.1 logit on average](../claims/map-growth-multi-grade-items-negligible-differences.md) [~W]
- [Item difficulty estimates from target-plus-adjacent-grade samples generally differ from original estimates about as much as on-grade estimates do, with mean differences within 0.11 logit](../claims/map-growth-three-grade-calibration-comparable-to-original.md) [~W]
- [Point measure correlations were unchanged by the difficulty adjustment because the new person ability estimates are linear transformations of the old ones](../claims/map-k2-point-measure-correlations-unchanged.md) [~W]
- [The Rasch assessment model demonstrates high discriminative performance with area under the curve of 0.93](../claims/rasch-model-high-discriminative-performance.md) [+M]
- [Item response theory analysis identifies image optimization, structure diameter, and structure surface distance as the most difficult assessment items](../claims/irt-identifies-most-difficult-ultrasound-items.md) [+M]
- [Both WGS and RLG detect the same significant interaction between teaching format and learning disposition in the empirical dataset](../claims/wgs-rlg-same-interaction-effect.md) [+M]
- [A 35-student PHYS3313 class showed an average estimated learning gain of +0.8-logit on the 18-item PSCI-BETA scale, raising the odds of answering all items correctly by a factor of 2.2](../claims/psci-learning-gain-0-8-logit.md) [+M]
- [A 30-item Rasch calibration of the PSCI-ALPHA on a pooled sample of 83 response patterns satisfies the Rasch model, with item 7.1 easiest (β=-1.31) and item 4.4 most difficult (β=1.24), and independent-sample invariance supporting construct validity](../claims/psci-alpha-rasch-calibration-83-patterns.md) [+M]

## Related Research Methods
-

## Key Sources
- Shudong Wang, Marty McCall, Hong Jiao, & Gregg Harris. (2013). Construct Validity and Measurement Invariance of Computerized Adaptive Testing: Application to Measures of Academic Progress (MAP) Using Confirmatory Factor Analysis. Journal of Educational and Developmental Psychology, 3(1). https://doi.org/10.5539/jedp.v3n1p88
<!-- merged 2026-10-10 from theories/rasch-unidimensional-scaling-rit-map ("Unidimensional Rasch model scaling of MAP scores on the RIT scale"), misfiled as a theorie and a duplicate of this page: its body as it stood. Its bullets this page lacked were added above.
- Fernández-Carnero Samuel, Diaz-Pulido Belen, Méndez-Rodriguez Jorge, Pecos-Martin Daniel, Garcia-Miguel Santiago, Achalandabaso-Ochoa Alexander, Cuenca-Zaldívar Nicolas, Naranjo-Cinto Sr Fermín. (2026). Digital Simulation–Based Ultrasound Training for Physiotherapy Students: Prospective Randomized Controlled Trial. JMIR Medical Education. https://doi.org/10.2196/87897
- Rauf A, Backhaus J, Hammer S, König S. (2026). Comparing the Weighted Gain Score and a Rasch-Based Approach for Estimating Learning Outcomes in Medical Education: Quantitative Study. JMIR Medical Education. https://doi.org/10.2196/75516
- Emanuela Ene and Bruce J. Ackerson. (2013). Assessing Learning in Small Sized Physics Courses. https://arxiv.org/abs/1305.6602
- Vatsal Raina, Mark Gales. (2024). Question Difficulty Ranking for Multiple-Choice Reading Comprehension. ALTA Institute, University of Cambridge. https://arxiv.org/abs/2404.10704
- Josephine C. Meyer, Molly Griston, Gina Passante, Steven J. Pollock, and Bethany R. Wilcox (2026). Measuring student understanding in quantum computing: Development and validation of the Quantum Computing Conceptual Survey. https://arxiv.org/abs/2608.14459
- Mislevy, Robert J. (1995). Evidence and Inference in Educational Assessment. Educational Testing Service, RR-95-8-0NR. https://eric.ed.gov/?id=ED390888

# Unidimensional Rasch model scaling of MAP scores on the RIT scale

> **Theory** · [All theories](index.md)
> **Evidence** · 4 claims (4 for) · 4 studies (2 associational, 2 design), `q2` · 0 of 4 report an effect size · 4 claims rest on one study

## Description
All MAP tests assume a single latent achievement factor and are scaled on the unidimensional Rasch model with the RIT scale, linearly transformed from logits (RIT = logit x 10 + 200). The article's stated rationale is that "Rasch model has unique properties over other models", including sufficiency, separability, specific objectivity, and latent additivity, and that the model preserves the interpretability of the construct map and item order across the person-location range.

## Design Implications

### Context
#### Requirements
- The measurement model must preserve the order of items throughout the range of person locations consistent with the construct map's interpretational requirements
#### Constraints
- The unidimensionality premise treats complex traits like reading and math as coherent wholes; goal-area structure exists for domain sampling rather than to measure different traits

### Target Learners
- K-12 students in grades 3 to 9

### Target Learning Objectives
- Interpretable achievement scores for growth measurement in Reading and Mathematics

### Claims

- [Map Cat Unidimensional Factor Structure](../claims/map-cat-unidimensional-factor-structure.md) [+M]
- [Item calibration results from Pychometrik and the existing tool are mostly comparable across 1,180 AGC-calibrated MAP Growth items, with average RIT differences ranging from 0.33 (mathematics) to 0.91 (science)](../claims/pychometrik-existing-tool-comparable-calibration-real-data.md) [+W]
- [Average on-grade and all-grade item difficulty estimates differ by less than 0.1 logit for MAP Growth items](../claims/map-growth-ongrade-allgrade-mean-difference-under-01-logit.md) [+W]
- [Rescoring with new item parameters changed average ability estimates negligibly, with new and original scores correlated above 0.99](../claims/drift-impact-ability-estimates-negligible.md) [+W]

## Related Theories

- [RIT vertical equal-interval scale grounded in item response theory](../products/map-growth.md)
- [Testlet-level CFA as a method for assessing dimensionality of CAT data despite sparse item-level data](testlet-level-cfa-for-assessing-dimensionality-of-cat-data.md)

## Examples
-

## Key Sources
- Shudong Wang, Marty McCall, Hong Jiao, & Gregg Harris. (2013). Construct Validity and Measurement Invariance of Computerized Adaptive Testing: Application to Measures of Academic Progress (MAP) Using Confirmatory Factor Analysis. Journal of Educational and Developmental Psychology, 3(1). https://doi.org/10.5539/jedp.v3n1p88
-->
