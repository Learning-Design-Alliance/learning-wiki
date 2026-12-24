---
type: element
id: tiered-content
title: "Tiered Content"
description: "Offer the same concepts at multiple levels of complexity, text difficulty or modality matched to diagnosed readiness."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# Tiered Content

> **Element** · [All elements](index.md)
> **Evidence** · 14 claims (5 for, 7 mixed, 2 against) · 14 studies (8 causal, 3 qualitative, 2 design, 1 associational), `q1`–`q3` · 6 of 14 report an effect size · 13 claims rest on one study

## Description

Tiered content presents the same concepts at more than one level of complexity, text difficulty or modality, so that learners with different diagnosed readiness each work on the same learning goal through material they can access. The concept and the goal stay fixed. What varies is the vocabulary and syntax of a text, the amount of scaffolding around it, the density or pace of a presentation, or whether the input is text, video, audio or a diagram. Each learner is matched to a tier using a prior diagnostic, such as a reading-level measure, a pretest or a prior-performance record. The matching can be revised as new evidence arrives.

In practice the designer writes or generates two to four versions of one input, such as a passage, worked example, video or problem set. They label each version with the readiness it assumes and give each learner a route to the right version. Tiers work best when the learners can still talk about a shared topic afterwards. This differs from [Adaptive Difficulty](../elements/adaptive-difficulty.md), which adjusts task challenge continuously from performance. Tiered content is usually a smaller set of prepared versions chosen up front, with the option to move between them.

## Design Implications

### Context

#### Requirements

- A diagnostic of readiness that is valid for the content being tiered, such as reading level for texts or prior knowledge for conceptual material. Tiers are only as good as the placement.
- A single concept or learning goal specified before any versions are written, so the tiers differ in access and not in what is being learned.
- A way to author or produce each tier. Human authoring is one option. Generated versions need a check against the intended level (see Constraints).
- A route for moving a learner up or down a tier when the diagnosis proves wrong.
- A shared task, discussion or product, so that learners on different tiers can still come together. Teachers in one report valued [leveled articles on shared topics](../claims/leveled-articles-shared-topics-cohesion.md) [+W] for supporting a cohesive classroom experience across reading levels.

#### Constraints

- Tiers can be harder than intended or fail to separate. [LLM-generated leveled texts skew more complex than the intended Lexile level](../claims/generated-texts-skew-more-complex-than-intended.md) [-M] regardless of model or prompting approach. [Differentiated-AI EAP versions showed limited passage-level structural separation](../claims/limited-structural-separation-differentiated-versions.md) [-M], and automated complexity metrics failed to classify the intended proficiency labels. Check each tier's actual level rather than trusting the label.
- Coverage can thin out when learners are confined to one level. In a simulation of item pools, [on-grade pools caused content balancing failures for off-grade-ability students](../claims/content-balancing-fails-off-grade-on-grade-pools.md) [~M], while all-grade pools improved balancing. This is assessment evidence, not instructional. As a proposal, check that every tier covers the full concept set.
- Modality tiers are not neutral. Preservice teachers [rated a video as simpler and more superficial than a text with the same content](../claims/video-rated-simpler-than-text-study2.md) [~M]. A modality tier may therefore signal lower depth to teachers, and possibly to learners.
- Production cost multiplies with each tier and each concept. Few tiers and few concepts are easier to keep consistent.

### Target Learners

- Groups with a wide spread of reading level or prior knowledge, where a single text or presentation leaves some learners lost and others unchallenged.
- Learners with identified special needs or language-related difficulties. In a co-designed program, teachers judged the content [too difficult for students with special needs](../claims/pal-content-assessment-math-over-french-accessibility.md) [~M]. They also suggested fewer topics with more repetition. This is a teacher judgement from one qualitative study, and it motivates tiering without testing it.
- Second-language or academic-English readers, where proficiency strata are explicit (see the differentiated-materials claim below).
- Learners who prefer or need a different modality. Most participants [requesting added figures, tables or videos](../claims/visual-element-requests-control-arm-multimodal.md) [+M] were control-arm multimodal learners who perceived the standard content as text-based.

### Target Learning Goals

- Comprehension of the same core concepts by learners who start at different levels, especially reading comprehension.
- Vocabulary and language skills where the level of input can be set per skill. One experiment found [progress was greatest when vocabulary questions matched the student's level while grammar and reading comprehension questions were set one level lower](../claims/personalized-strategy-vocabulary-matched-grammar-reading-lower.md) [+M]. This is evidence about question difficulty, not about tiered input, but it suggests that tier choice can differ by sub-skill.
- Growth toward harder material over time. In a district study, teachers [assigned articles above students' STAR Lexile levels](../claims/readworks-assignment-difficulty-growth-association.md) [~M], and greater STAR growth related to completing more, harder and more accurate assignments. This is an association only, and it does not show that harder tiers cause growth.

### Affordances

- Matches input to [educational readiness](../principles/educational-readiness.md), so learners are not blocked by language or prerequisite knowledge.
- Makes text easier to access through [accessible vocabulary and syntax](../principles/accessible-vocabulary-syntax.md) in the lower tiers.
- Supports [multimodal instruction](../principles/multimodal-instruction.md) and the choice of [modality](../principles/modality.md) by offering the same concept as text, audio, video or diagram.
- Fits [universal design for learning](../principles/universal-design-for-learning.md) by building multiple means of access into the content.
- Manages [cognitive load](../principles/cognitive-load-theory.md). Slower or simpler presentation helps when content is complex and makes little difference when it is simple (see Claims).
- Helps keep learners near [intermediate difficulty](../principles/intermediate-difficulty.md) when tiers are placed just above current ability.
- A [clear structure](../principles/clear-structure.md) that is the same across tiers lets learners on different tiers share a map of the concept.

### Claims

- [Differentiated-AI materials exceeded unified-AI materials on reading comprehension](../claims/within-stratum-differentiated-advantage-reading-comprehension.md) [+S] within each proficiency stratum. The advantage was d = 1.40 for high-proficiency learners and d = 0.60 for low-proficiency learners, and it was smallest for the intermediate group. This is the closest test of tiering in the wiki. The comparison was between differentiated-AI and unified-AI materials.
- [Limited structural separation](../claims/limited-structural-separation-differentiated-versions.md) [-M] shows that the labelled tiers in that same study were not clearly distinct on automated complexity metrics. A benefit can appear even when the tiers differ little structurally, so verify tier quality independently.
- [LLM-generated leveled texts skew more complex than intended](../claims/generated-texts-skew-more-complex-than-intended.md) [-M]. Do not use generated "easier" versions without checking their level.
- [Slow video presentation speed produces more efficient learning](../claims/slow-speed-learning-efficiency-complexity-interaction.md) [~M] for medium and high complexity content, with no difference for low complexity content. This suggests that a pacing tier matters only when content is complex.
- [Children who interacted with multiple complexity phases and completed above-average actions](../claims/ecolab-multi-phase-above-average-gains-odds-ratio.md) [+M] were far more likely to achieve above-average learning gains. It concerns progression through complexity phases and not separate tiers.
- [Teachers valued leveled articles on shared topics](../claims/leveled-articles-shared-topics-cohesion.md) [+W] for supporting a cohesive classroom experience across reading levels.
- [Teachers judged content too difficult for students with special needs](../claims/pal-content-assessment-math-over-french-accessibility.md) [~M] and proposed fewer topics with more repetition. This is a qualitative reason to offer an accessible tier.
- [Participants requesting added visuals were mostly control-arm multimodal learners](../claims/visual-element-requests-control-arm-multimodal.md) [+M], which points to a modality-matching need.
- [Video was rated simpler and more superficial than text](../claims/video-rated-simpler-than-text-study2.md) [~M], which is a caution for modality tiers.
- [On-grade pools cause content balancing failures for off-grade-ability students](../claims/content-balancing-fails-off-grade-on-grade-pools.md) [~M], which is a caution for coverage within tiers.
- [Vocabulary matched to level with grammar and reading one level lower](../claims/personalized-strategy-vocabulary-matched-grammar-reading-lower.md) [+M] gave the greatest progress. This suggests tier placement can differ by sub-skill.
- [Assigned articles above students' Lexile levels and growth](../claims/readworks-assignment-difficulty-growth-association.md) [~M] is an association, not evidence that higher tiers cause gains.

No claim in this wiki tests human-authored tiers assigned from a diagnostic against a single-level version. The guidance on placement, the number of tiers and moving learners between tiers is a proposal.
- [In the Talk of the Town trial, some teachers felt the targeted language activities were not matched to the level of the pupils chosen for them](../claims/tott-targeted-interventions-mismatch-challenge.md) [~W]
- [The Proficiency × Material interaction on reading comprehension was significant, indicating heterogeneous material effects across proficiency strata](../claims/proficiency-material-interaction-reading-comprehension.md) [~W]

## Related Elements

- [Adaptive Difficulty](../elements/adaptive-difficulty.md): continuous adjustment of challenge, as opposed to prepared tiers.
- [Adaptive Learning](../elements/adaptive-learning.md): systems that can select the tier automatically.
- [Adaptive learning systems that calibrate tasks to the zone of proximal development](../elements/adaptive-systems-calibrate-zpd.md): a rationale for placing tiers just above current ability.
- [Adaptive Mastery Learning](../elements/adaptive-mastery-learning.md): moves learners through content by demonstrated mastery.
- [Accommodations](../elements/accommodations.md): individual adjustments that may be needed beyond the available tiers.
- [Assigned Readings](../elements/assigned-readings.md): the most common input to be tiered.
- [Imbedded Aids: textbook redesign placing teacher-like assistance in the text](../elements/imbedded-aids-textbooks.md): support built into a text, an alternative or complement to separate tiers.
- [Progressive Disclosure](../elements/progressive-disclosure.md): reveals complexity in stages within a single version.
- [Provide guidance](../elements/provide-guidance.md): scaffolding that can be added to lower tiers.
- [Direct instruction](../elements/direct-instruction.md): a teacher-led alternative route for learners who need more support.
- [AI-powered MTSS intervention plan generator](../elements/ai-mtss-plan-generator-reviewable-recommendations.md): a possible source of diagnosis that could drive tier placement.

## Examples
- Patterns that use this element are listed in the reverse index.

## Key Sources
- Li, S., & Meyer, J. P. (2019). Simulation study for evaluating MAP® Growth™ grade-level item pools. Portland, OR: NWEA. https://www.nwea.org/research/publication/simulation-study-for-evaluating-map-growth-item-pools-with-grade-level-constraints/
- Rosemary Luckin & Benedict du Boulay. (2016). Reflections on the Ecolab and the Zone of Proximal Development. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-015-0072-x
- Chieh-Yang Huang, Jing Wei, and Ting-Hao Kenneth Huang. (2024). Generating Educational Materials with Different Levels of Readability using LLMs. In2Writing 2024. [doi:10.1145/3690712.3690718](https://doi.org/10.1145/3690712.3690718)
- Tare, M., Nobles, S., & Xiao, W. (2018). Partnerships that work: Tapping research to address learner variability in young readers. Washington, DC: Digital Promise Global. https://digitalpromise.dspacedirect.org/items/e59c6e47-4209-4187-a0ef-b8da08283ec6 [doi:10.51388/20.500.12265/67](https://doi.org/10.51388/20.500.12265/67)
- Gao X 2026
- Simard, L., Bouchard, J., Lavallière, M., & Chevrette, T. (2023). Promoting physical activity and academic achievement through physically active learning: Qualitative perspectives of co-design and implementation processes. PLoS ONE, 18(11), e0294422. https://doi.org/10.1371/journal.pone.0294422
- Yi-Ting Huang, Meng Chang Chen, and Yeali S. Sun. (2018). Development and Evaluation of a Personalized Computer-aided Question Generation for English Learners to Improve Proficiency and Correct Mistakes. IEEE Transactions on Emerging Topics in Computing. Originally published 2014. [doi:10.48550/arXiv.1808.09732](https://doi.org/10.48550/arXiv.1808.09732)
- Tare, M. & Shell, A. R. (2019). Designing for learner variability: Examining the impact of research-based edtech in the classroom. Washington, DC: Digital Promise Global. https://digitalpromise.dspacedirect.org/items/82839c44-adb1-400c-b422-9bfbbca65985 [doi:10.51388/20.500.12265/81](https://doi.org/10.51388/20.500.12265/81)
- Jarraya M, Rekik G, Belkhir Y, Chtourou H, Nikolaidis PT, Rosemann T and Knechtle B (2019). Which Presentation Speed Is Better for Learning Basketball Tactical Actions Through Video Modeling Examples? The Influence of Content Complexity. Front. Psychol. 10:2356. https://doi.org/10.3389/fpsyg.2019.02356
- Sabine Schlag, Sabine Glock. (2024). The roles that students' ethnicity and achievement levels play in teachers' choice of learning materials in online teaching: evidence from two experimental studies. Instructional Science. https://doi.org/10.1007/s11251-024-09681-9
- Christine M Micheel, Ingrid A Anderson, Patricia Lee, Sheau-Chiann Chen, Katy Justiss, Nunzia B Giuse, Fei Ye, Sheila V Kusnoor, Mia A Levy. (2017). Internet-Based Assessment of Oncology Health Care Professional Learning Style and Optimization of Materials for Web-Based Learning: Controlled Trial With Concealed Allocation. Journal of Medical Internet Research. https://doi.org/10.2196/jmir.7506
- Gao X 2026 (2)
