---
type: element
id: text-set-curation
title: "Text Set Curation"
description: "Assemble several texts that vary on one instructive dimension, such as genre, stance or reliability."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# Text Set Curation

> **Element** · [All elements](index.md)
> **Evidence** · 6 claims (2 mixed, 4 against) · 6 studies (3 design, 1 causal, 1 review, 1 theoretical), `q1`–`q2` · 0 of 6 report an effect size · 6 claims rest on one study

## Description

Text set curation is the compose step in which a designer or course-building agent assembles several texts that differ on one instructive dimension while staying alike on the others. The dimension might be genre, stance toward a topic, or reliability of the source. The set is meant to be read together, so the contrast carries the lesson. Each text is chosen because it shows a different value on the chosen dimension, and the set as a whole is chosen so the learner can see that dimension clearly. Typical outputs are a short list of readings on one topic, with a note on how they differ and what the learner should compare.

The element works by holding everything except the target dimension roughly constant. Topic, length, difficulty and format are the usual candidates to control. Texts can be drawn from existing sources, for example as [Assigned Readings](../elements/assigned-readings.md), or written or adapted for the purpose. [Twenty-seven scaled passages](../elements/twenty-seven-scaled-passages.md) is an example of passages scaled on named text features. The proposal in this page is that the curator states the target dimension first, then selects texts, then checks that the other features do not vary in ways that would confuse the contrast. No claim in this wiki tests text set curation directly. The guidance below is a proposal, and the cited claims bear only on the edges of the step, mainly where an LLM is used to produce or vary texts.

## Design Implications

### Context

#### Requirements

- A named target dimension (genre, stance, reliability or similar) that the lesson wants learners to notice. Without it the set is only a reading list.
- A pool of candidate texts, either existing sources or texts that can be generated or adapted, with enough range on the target dimension to show real contrast.
- A check that nuisance features such as topic, length and reading difficulty are close enough across texts that the target dimension is what stands out. This is a proposal, not a tested procedure.
- A human review of every text before it enters the set, especially for facts, citations and the claimed value on the target dimension (for example, whether a text really is the unreliable one).
- A short framing note or task for the learner that points at the dimension, so the contrast is not left to chance.

#### Constraints

- LLM-generated candidate texts may be flawed in ways that matter for a reliability contrast. One first-hand test found [inaccurate, weakly reasoned and unoriginal ChatGPT text, with wrongly attributed references](../claims/chatgpt-output-inaccuracy-nonoriginality.md) [-W]. Generated texts need fact and citation checks.
- Generated candidates are quick to obtain. A [GPT-3 demonstration produced a plausible essay with a heading and citation from a one-sentence prompt](../claims/gpt3-generates-plausible-student-essay.md) [~W]. The claim shows only that such output can be produced easily and read as coherent. As a proposal, the review of each text should not rest on how it reads.
- When an LLM rewrites texts to create variants, length can drift. In one study, [the tested models produced shorter texts than the originals whether simplifying or complexifying](../claims/llm-length-bias-shorter-texts.md) [-M]. Length can become an unintended second dimension in the set.
- Prompting a model to vary a quality can fail to give the intended spread. In one writing-simulation study, [zero-shot prompting collapsed proficiency variation toward an idealized high-scoring population and produced longer essays than real students](../claims/prompting-collapses-proficiency-variation-toward-idealized-students.md) [-M]. Generated "weaker" or "different" texts may therefore not span the contrast the designer intends.
- Generated sets can lack variety in content. In one study, [fine-tuned 8B story generators repeated names, animals, locations and activities](../claims/finetuned-story-repetition-suboptimal-diversity.md) [-M]. Surface repetition across texts can blur the dimension the set is meant to isolate.
- Texts from different sources can differ in surface features that are unrelated to the target. [AI-generated question datasets were longer, syntactically deeper and overlapped less with Bloom trigger verbs than human-curated data](../claims/ood-aeq-textual-characteristics-differ-iid.md) [~M]. This suggests checking surface features when mixing human and generated texts.

### Target Learners

- Learners who can already read each text on its own and are ready to compare texts, not only to decode them.
- Learners who need practice judging sources, noticing how authors position themselves, or telling genre conventions apart.
- Mixed-ability groups, provided the texts in the set are matched for readability. This is a proposal.

### Target Learning Goals

- Identify and describe how texts differ on the chosen dimension (genre, stance, reliability).
- Judge the credibility or purpose of a text by comparing it with others on the same topic.
- Transfer the contrast to new texts outside the set.
- Build an organized picture of a topic from several viewpoints or forms.

### Affordances

These links are proposals. No claim in this wiki tests the element against these principles.

- [Co-presence of text](../principles/co-presence-of-text.md): a curated set puts the contrasting texts in view together, so learners can compare features directly.
- [Interleaving](../principles/interleaving.md): alternating between texts of different genre or stance within a set mixes the categories the learner must tell apart.
- [Knowledge organization](../principles/knowledge-organization.md): a set organized around one dimension gives learners a structure for sorting what they read.
- [Rhetorical skill development](../principles/rhetorical-skill-development.md): seeing the same topic handled in different genres or stances shows learners the rhetorical choices behind each.
- [Authentic audiences and purposes](../principles/authentic-audiences-purposes.md): texts written for different real audiences make purpose a visible part of the contrast.
- [Elaborative reasoning](../principles/elaborative-reasoning.md): asking why texts differ invites explanation beyond identifying the difference.

### Claims

- [ChatGPT-generated text showed inaccuracy, weak logical flow and non-originality in one first-hand test](../claims/chatgpt-output-inaccuracy-nonoriginality.md) [-W]: generated candidates need review, especially when reliability is the target dimension.
- [GPT-3 produced a plausible essay with heading and citation on its first attempt](../claims/gpt3-generates-plausible-student-essay.md) [~W]: an LLM can supply a coherent candidate text from a one-sentence prompt, which shows how easily generated candidates can be obtained.
- [Tested LLMs tended to produce shorter texts than the originals](../claims/llm-length-bias-shorter-texts.md) [-M]: LLM-made variants may differ in length from their sources, a confound to check.
- [Zero-shot prompting collapsed proficiency variation toward idealized students](../claims/prompting-collapses-proficiency-variation-toward-idealized-students.md) [-M]: prompting for variation along a dimension may not produce the intended spread.
- [Fine-tuned story models showed suboptimal inter-story diversity](../claims/finetuned-story-repetition-suboptimal-diversity.md) [-M]: generated texts can repeat content, which weakens a set meant to vary on one dimension only.
- [AI-generated OOD question datasets differed in length, syntactic depth and verb overlap from human-curated data](../claims/ood-aeq-textual-characteristics-differ-iid.md) [~M]: texts from different origins can differ in surface features, so mixed sets need a surface check.

## Related Elements

- [Assigned Readings](../elements/assigned-readings.md): a common source of existing texts for a set, and the usual way the set reaches learners.
- [Twenty-seven scaled passages](../elements/twenty-seven-scaled-passages.md): an example of passages scaled on named text features, relevant for controlling non-target dimensions.
- [ChatGPT as a lesson-adaptation and brainstorming tool for mathematics teachers' generative learning design](../elements/chatgpt-teacher-lesson-planning-tool-element.md): an example of a teacher using an LLM to adapt materials, which is related to generating or adapting candidate texts.

## Examples
- Patterns that use this element are listed in the reverse index.

## Key Sources
- Dwivedi 2023
- Qian Shen, Fanghua Cao, Min Yao, Shlok Gilda, Bonnie J. Dorr, Walter L. Leite. (2026). Children's English Reading Story Generation via Supervised Fine-Tuning of Compact LLMs with Controllable Difficulty and Safety. https://arxiv.org/abs/2605.13709 [doi:10.48550/arxiv.2605.13709](https://doi.org/10.48550/arxiv.2605.13709)
- Mike Sharples. (2022). Automated Essay Writing: An AIED Opinion. International Journal of Artificial Intelligence in Education. https://doi.org/10.1007/s40593-022-00300-7
- Chieh-Yang Huang, Jing Wei, and Ting-Hao Kenneth Huang. (2024). Generating Educational Materials with Different Levels of Readability using LLMs. In2Writing 2024. [doi:10.1145/3690712.3690718](https://doi.org/10.1145/3690712.3690718)
- Michael Lawrence Castanares, Princess Ventures, and Allan Tan. (2026). Evaluation of Pre-trained Models for Pedagogical Assessment of NovelAI-Assisted Educational Questions. Preprint. https://arxiv.org/abs/2609.27749 [doi:10.48550/arxiv.2609.27749](https://doi.org/10.48550/arxiv.2609.27749)
- Heejin Do, Jakub Kontak, Mrinmaya Sachan. (2026). SWIM: Student Writing Simulation via Proficiency-Conditioned Generation. arXiv preprint arXiv:2609.03215. https://arxiv.org/abs/2609.03215 [doi:10.48550/arxiv.2609.03215](https://doi.org/10.48550/arxiv.2609.03215)
- Heejin Do, Jakub Kontak, Mrinmaya Sachan. (2026). SWIM: Student Writing Simulation via Proficiency-Conditioned Generation. arXiv preprint arXiv:2609.03215. https://arxiv.org/abs/2609.03215
