---
type: element
id: transfer-tasks
title: Transfer Tasks
description: A transfer task requires learners to apply learned knowledge or skills to a novel problem or context different from the one in which they were taught.
canonical: true
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-30
---

# Transfer Tasks

> **Element** · [All elements](index.md)
> **Evidence** · 24 claims (11 for, 12 mixed, 1 against) · 27 studies (18 causal, 3 quant-synthesis, 2 review, 2 design, 1 qualitative, 1 theoretical), `q1`–`q4` · 9 of 27 report an effect size · 20 claims rest on one study

## Description
A transfer task asks learners to apply what they have learned to a new problem, context, or situation that differs in surface features from the original instruction. It functions both as an assessment of whether learning is flexible rather than rote and as an instructional event that itself deepens abstraction of the underlying principle.

## Design Implications

Transfer tasks are the primary way to verify and build far transfer, since performance on near-identical problems overstates learning [Analogical reasoning supports transfer to novel contexts.](../claims/comparing-contrasting-cases-improves-learning.md) [+M]. Effective transfer tasks vary surface features while preserving deep structure, forcing learners to abstract the principle rather than memorize the procedure. Comparing multiple cases that share structure but differ in context improves both learning and transfer [Comparing contrasting cases improves learning.](../claims/comparing-contrasting-cases-improves-learning.md) [+S], and encountering the same concept across varied contexts builds the flexible representations transfer requires [Cognitive flexibility theory prescribes multiple representations across cases.](../claims/cognitive-flexibility-theory-multiple-cases.md) [+M].

### Context
#### Requirements
- A target principle or schema that is genuinely invariant across the training and transfer contexts
- Sufficient initial instruction or worked examples so learners have something to transfer ([Practice](practice.md), [Demonstration](demonstration.md))
- Deliberate variation in surface features between instruction and the transfer task
- Prompts that direct attention to structural similarity, not just a new cover story ([Analogies](analogies.md))

#### Constraints
- Transfer fails when learners encode knowledge tied to a single context; instruction in one exemplar format produces poor far transfer [Comparing contrasting cases improves learning.](../claims/comparing-contrasting-cases-improves-learning.md) [-S]
- Unsupported transfer tasks overload novices, who lack the schemas to bridge the gap between instruction and the novel problem [Cognitive overload degrades learning.](../claims/cognitive-overload-degrades-learning.md) [-S] — transfer tasks for novices need scaffolds or faded support
- Learners frequently fail to spontaneously retrieve relevant prior knowledge; without an activation prompt or analogy cue, they treat the new problem as unrelated [Analogical reasoning supports transfer to novel contexts.](../claims/comparing-contrasting-cases-improves-learning.md) [~M]
- Transfer tasks are poor initial instruction — they assess or consolidate, but cannot substitute for building the schema first

### Target Learners
- Learners who have already achieved basic competence and need to generalize beyond the taught examples
- Intermediate learners benefit most from comparing multiple cases before attempting transfer [Comparing contrasting cases improves learning.](../claims/comparing-contrasting-cases-improves-learning.md) [+M]
- Novices need heavily scaffolded or near-transfer versions first; unsupported far-transfer tasks overwhelm them [Cognitive overload degrades learning.](../claims/cognitive-overload-degrades-learning.md) [-S]

### Target Learning Goals
- Far transfer: applying principles to structurally similar but superficially different problems
- Conceptual understanding: distinguishing deep structure from surface features
- Adaptive expertise: preparing learners for problems not covered in instruction

### Affordances
- [Analogical Reasoning](../principles/analogical-reasoning.md) — a transfer task enacts this principle by requiring learners to map a known solution structure onto a new situation; well-designed tasks make the mapping the object of learning rather than an incidental byproduct
- [Cognitive Flexibility](../principles/cognitive-flexibility.md) — sequencing multiple transfer tasks across varied contexts enacts this principle by preventing the formation of single-context knowledge representations
- [Active Learning](../principles/active-learning.md) — transfer tasks require generative application rather than recognition or recall, producing the retrieval and elaboration that strengthen schemas
- [Authentic Audiences & Purposes](../principles/authentic-audiences-purposes.md) — transfer tasks set in realistic contexts give learners a purpose for applying knowledge beyond "the teacher asked"

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Student performance on design problems correlates negligibly with traditional project grades, suggesting DPs capture distinct transfer-oriented HOT dimensions](../claims/dp-grades-uncorrelated-with-project-grades.md) [~W] — attached 2026-10-11 from Ahmad D. Suleiman et al. (2026), which proposed "Design problems (DPs): concise scenario-based transfer prompts for assessing higher-order thinking in PjBL"; tests this page's relationship.
- [Half of LLM-generated design problems received perfect expert ratings, though common failure modes included scenarios too similar to the original project and ambiguous scope](../claims/llm-dp-quality-failure-modes.md) [+W] — attached 2026-10-11 from Ahmad D. Suleiman et al. (2026), which proposed "Design problems (DPs): concise scenario-based transfer prompts for assessing higher-order thinking in PjBL".
- [Transfer task performance is the critical measure of what adaptive training accomplishes](../claims/transfer-task-measures-adaptive-training-effectiveness.md) [+W]
- [Teachers designed tasks with dilemmas, unfamiliar scenarios, and differentiation intended to support transfer, without assessing capability](../claims/capability-oriented-design-dimension.md) [~W]
- [Proposition 4: evidence gathered through distinct demands supports capability claims better than multiple records of the same performance](../claims/proposition-4-distinct-evidence-demands.md) [~W]
- [Cognitive strategy application in a far-transfer task after hybrid training depends on the specific strategy: text highlighting transferred, conducting experiments did not versus non-hybrid training](../claims/far-transfer-cognitive-strategy-application-strategy-dependent.md) [~W]
- [The improved probabilistic inference of VGPs generalizes to a novel auditory tone-location discrimination task](../claims/vgp-improved-inference-auditory-task.md) [+W]
- [Training-specific generalization: Extent training promotes transfer to novel amplitudes whereas Angular training supports transfer to novel directions](../claims/training-specific-generalization-extent-angular.md) [~W]
- [In experiment 1, novel movement transitions were performed better in the Compatible and Incompatible groups than in the New group, while initially learned transitions were retained better in the Same group.](../claims/exp1-learned-novel-transition-performance.md) [~W]
- [The largest experimental–control difference appeared at the specific transfer level](../claims/hypertext-text-specific-transfer-advantage.md) [+W]
- [Students across all conditions demonstrated significant pre-post learning gains on near-transfer physics questions, but not on far-transfer questions](../claims/significant-near-transfer-learning-gains-all-conditions.md) [~W]
- [Tumour-stage reasoning scores rose significantly from pre-test to post-test for both near transfer (r = 0.75) and far transfer (r = 0.78), in one uncontrolled pre-post study](../claims/tumour-stage-reasoning-gains-near-far-transfer.md) [+W]
- [Initial patient impressions improved significantly for far transfer (r = 0.73) but not for near transfer (p = 0.12)](../claims/initial-impressions-far-transfer-gain.md) [~W]
- [In the 2D transfer task, novices with straight instruments made fewer errors than those with curved instruments, with no difference in performance score or time](../claims/2d-transfer-task-fewer-errors-straight-instruments.md) [~W] — attached 2026-11-07 from Hidding Johanna et al. (2024), which proposed "Novel unvalidated laparoscopic transfer task combining FLS cutting and suturing skills".
- [In the transfer task with curved instruments, the 3D group showed better performance and significantly fewer errors than the 2D group](../claims/3d-transfer-task-better-performance-fewer-errors.md) [~W] — attached 2026-11-07 from Hidding Johanna et al. (2024), which proposed "Novel unvalidated laparoscopic transfer task combining FLS cutting and suturing skills".
- [In the LearnerAgent simulation, only the Deep Learner achieves sustained cognitive growth, and trap questions expose Surface Learner's brittle knowledge](../claims/learneragent-only-deep-learner-sustained-growth.md) [+W] — attached 2026-11-21 from Yu Yuan et al. (2025), which proposed "Trap questions: structurally similar items with subtle contextual shifts that diagnose shallow knowledge beyond rote learning"; tests this page's relationship.
- [Near transfer items are answered correctly more often than far transfer items regardless of feedback type](../claims/near-transfer-scores-exceed-far-transfer-scores-mcq-feedback.md) [~W]
- [Near transfer questions are answered better than far transfer questions regardless of intervention](../claims/near-transfer-exceeds-far-transfer.md) [+W]

## The evidence by question

- *Does learning across varied contexts or varied tasks of a type, rather than repeating one, produce transfer to new cases?* [Encoding variability across varied example contexts produces decontextualization supporting transfer (review reports DiVesta and Peverly)](../claims/encoding-variability-decontextualization-transfer.md) [+M]
- *Does instruction that raises near transfer also raise far transfer to a different domain or form?* [Learning techniques have smaller average effects on deep than on surface outcomes, and somewhat smaller effects on far than on near transfer](../claims/learning-techniques-smaller-effects-on-deep-learning-and-far-transfer.md) [~M]

## Related Elements
- [Practice](practice.md) — transfer tasks are the most demanding form of practice; they follow, not replace, skill-building practice
- [Case Studies](case-studies.md) — multiple cases with shared structure are the raw material for building transferable schemas
- [Analogies](analogies.md) — explicit analogy cues help learners retrieve relevant knowledge during transfer
- [Fading](fading.md) — support on transfer tasks should fade as learners gain competence
- [Application of Knowledge](application-of-knowledge.md) — the broader element family; transfer tasks are the variant emphasizing novelty of context

## Patterns That Use This Element
- [Cognitive Flexibility Theory](../theories/cognitive-flexibility-theory.md) — ill-structured domains are taught through criss-crossing cases and transfer demands
- [4C/ID](../patterns/4cid-four-component-instructional-design.md) — learning tasks sequenced from simple to complex with increasing context variation
- [Authentic Assessment](../patterns/authentic-assessment.md) — transfer tasks double as assessments of applied competence
- [Case-Based Learning](../patterns/case-based-learning.md) — successive cases function as near-transfer opportunities [Case-based learning improves exam performance.](../claims/case-based-learning-improves-exam-performance.md) [+M]

## Examples

**[Comparing Cases](../strategies/comparing-contrasting-cases.md)** — Learners study two worked examples with identical structure but different surface features, then solve a third novel problem; the comparison prompts abstraction of the shared principle.

**[PBL (Problem-Based Learning)](https://www.maa.org/external_archive/joma/Volume7/pbl/index.html)** — Medical and engineering curricula present novel clinical or design problems that require applying previously learned concepts to unfamiliar presentations.

**Bransford & Schwartz's "Preparation for Future Learning"** — Contrasting-case activities that precede instruction measurably improve learners' ability to transfer to new problems.

**[Khan Academy Mastery System](https://www.khanacademy.org)** — Spaced, varied problem sets that re-present a skill in new contexts after initial practice, functioning as near-transfer tasks.
- [Evaluate proposed instructional approaches with controlled experiments measuring far-transfer problem solving](../strategies/experimental-tests-functional-intelligence-effects.md)

## Key Sources
- Bransford, J. D., & Schwartz, D. L. (1999). Rethinking transfer: A simple proposal with multiple implications. *Review of Research in Education, 24*(1), 61–100. [doi:10.3102/0091732X024001061](https://doi.org/10.3102/0091732X024001061)
- Schwartz, D. L., Chase, C., Chin, D. B., & Oppezzo, M. (2011). Practicing versus inventing with contrasting cases: The effects of telling first on learning and transfer. *Journal of Educational Psychology, 103*(4), 759–775. [doi:10.1037/a0025140](https://doi.org/10.1037/a0025140)
- Barnett, S. M., & Ceci, S. J. (2002). When and where do we apply what we learn? A taxonomy for far transfer. *Psychological Bulletin, 128*(4), 612–637. [doi:10.1037/0033-2909.128.4.612](https://doi.org/10.1037/0033-2909.128.4.612)
- Gentner, D., Loewenstein, J., & Thompson, L. (2003). Learning and transfer: A general role for analogical encoding. *Journal of Educational Psychology, 95*(2), 393–408. [doi:10.1037/0022-0663.95.2.393](https://doi.org/10.1037/0022-0663.95.2.393)