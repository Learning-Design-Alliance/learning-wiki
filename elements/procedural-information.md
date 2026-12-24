---
type: element
id: procedural-information
title: Procedural Information
description: Step-by-step instructions and just-in-time guidance to assist learners in acquiring procedural fluency.
canonical: true
status: review
generated:
  by: "claude/unspecified"
  at: 2026-08-29
sources:
  - id: van-merrienboer-2002
    title: "van Merriënboer, J. J. G., Clark, R. E., & de Croock, M. B. M. (2002). Blueprints for complex learning: The 4C/ID-model. *Educational Psychology Review, 14*(1), 57–71"
    author: "van Merriënboer, J. J. G., Clark, R. E., & de Croock, M. B. M"
  - id: sweller-1985
    resource: "https://doi.org/10.1207/s1532690xci0201_3"
    title: "Sweller, J., & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction, 2*(1), 59–89"
    author: "Sweller, J., & Cooper, G. A"
  - id: kester-2004
    title: "Kester, L., Kirschner, P. A., & van Merriënboer, J. J. G. (2004). Timing of information presentation in learning statistics. *Instructional Science, 32*(1), 31–52"
    author: "Kester, L., Kirschner, P. A., & van Merriënboer, J. J. G"
---

# Procedural Information

> **Element** · [All elements](index.md)
> **Evidence** · 10 claims (9 for, 1 mixed) · 15 studies (10 causal, 4 review, 1 theoretical), `q2`–`q3` · 0 of 15 report an effect size · 4 claims rest on one study

## Description
Procedural information provides step-by-step instructions — "how-to" guidance — that supports learners in performing the recurrent, algorithmic components of a task. In [Four-Component Instructional Design](../patterns/4cid-four-component-instructional-design.md) it is one of two forms of supportive information, presented *just in time* during task performance rather than up front, so that learners can act while consulting the steps rather than memorizing them first.

## Design Implications

Procedural information reduces the working-memory burden of executing routine task steps, freeing capacity for the non-recurrent reasoning that constitutes real learning [Chunking reduces working memory load.](../claims/chunking-reduces-working-memory-load.md) [+S]. It is most effective when delivered at the moment of need — embedded in the task interface or available on demand — rather than as a pre-task lecture, which forces learners to hold steps in memory before they can apply them [In one short circuits task, novices learn more from examples alone or examples before problems than from problems alone or problems before examples](../claims/worked-examples-with-practice-improve-transfer.md) [+M]. Presenting steps as small, ordered units with clear conditions for each action supports encoding into automated schemas [Worked examples reduce unnecessary search for novices.](../claims/worked-examples-reduce-novice-search.md) [+M].

### Context
#### Requirements
- A task analysis identifying the recurrent, rule-based components of the task (the "how" steps distinct from the "why" of [Mental Models](mental-models.md))
- Just-in-time delivery: steps available at the point of action, ideally in the task environment ([Performance Support](performance-support.md))
- Opportunities to apply the steps immediately, so guidance converts into fluency through [Practice](practice.md) and [Part-Task Practice](part-task-practice.md)
- A plan for fading: as steps become automated, the information should be withdrawn [Fading support promotes transfer of responsibility.](../claims/fading-support-promotes-transfer-of-responsibility.md) [+M]

#### Constraints
- Presenting all procedural detail before practice overloads novices and produces inert knowledge; just-in-time presentation outperforms just-in-case presentation (Kester, Kirschner & van Merriënboer, 2004, in Key Sources; no claim page records this study yet)
- Over-reliance on step-by-step guidance can produce dependency: learners follow rules without understanding when they apply, harming transfer to variant tasks [Worked-example guidance becomes less effective as learner expertise increases.](../claims/worked-examples-less-effective-with-expertise.md) [~M]
- Poorly suited to non-recurrent, heuristic task aspects, where rigid steps mislead; those require [Mental Models](mental-models.md) and [Cognitive Strategies](cognitive-strategies.md) instead

### Target Learners
- Novices who lack automated procedures and would otherwise flounder in unguided search [Worked examples reduce unnecessary search for novices.](../claims/worked-examples-reduce-novice-search.md) [+M]
- Learners in vocational and technical training where correct execution of standard procedures is safety- or performance-critical
- Less beneficial for experienced learners, who find explicit step guidance redundant and may perform worse with it [Worked-example guidance becomes less effective as learner expertise increases.](../claims/worked-examples-less-effective-with-expertise.md) [~M]

### Target Learning Goals
- Procedural fluency: accurate, efficient execution of routine task steps
- Automation: converting deliberate steps into effortless routines through repeated guided practice [Part-task practice reduces load for novices.](../claims/part-task-practice-reduces-load-for-novices.md) [+M]
- Error reduction in rule-based task components

### Affordances
- [Cognitive Load Management](../principles/cognitive-load-management.md) — by externalizing routine steps, procedural information keeps learners from holding instructions in working memory while simultaneously performing the task, reserving capacity for schema construction
- [Scaffolding](../principles/scaffolding.md) — procedural information is a scaffold by design: it supports performance the learner cannot yet sustain alone and must be faded as steps automate
- [Worked Examples](../principles/worked-examples.md) — a worked example embeds procedural information in a demonstration; the annotated steps of the example *are* the procedure made visible [Worked examples reduce unnecessary search for novices.](../claims/worked-examples-reduce-novice-search.md) [+M]
- [Chunking](../principles/chunking.md) — effective procedural information groups steps into meaningful, ordered chunks matching the learner's processing capacity [Chunking reduces working memory load.](../claims/chunking-reduces-working-memory-load.md) [+S]

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [AR-based instructions significantly reduce error counts compared with conventional instructions during the more complex second ECMO cannulation training procedure](../claims/ar-instructions-fewer-errors-complex-ecmo-procedure.md) [+W] — attached 2026-11-08 from Wolf Julian et al. (2021), which proposed "HoloLens 2 AR step-by-step guide combining conventional text, images, and videos with simple 3D models".
- [AR instructions reduce knowledge-related errors by 66% in the complex ECMO training procedure, while handling errors are similar across instruction types](../claims/ar-instructions-66-percent-knowledge-error-reduction.md) [+W] — attached 2026-11-08 from Wolf Julian et al. (2021), which proposed "HoloLens 2 AR step-by-step guide combining conventional text, images, and videos with simple 3D models".
- [Adding a nodal point operation primer to video-assisted self-educational training yields a higher composed laparoscopic knot score than video-assisted learning alone in surgical novices](../claims/operation-primer-higher-composed-knot-score.md) [+W] — attached 2026-11-09 from Axt Steffen et al. (2018), which proposed "Nodal point operation primer booklet highlighting ten key steps of laparoscopic suturing and knotting"; tests this page's relationship.
- [Operation-primer-supported learners complete laparoscopic knots significantly faster than video-only learners](../claims/operation-primer-shorter-knotting-time.md) [+W] — attached 2026-11-09 from Axt Steffen et al. (2018), which proposed "Nodal point operation primer booklet highlighting ten key steps of laparoscopic suturing and knotting"; tests this page's relationship.

## The evidence by question

- *Do novices learn more from studying worked examples than from solving the same problems unaided?* [In one short circuits task, novices learn more from examples alone or examples before problems than from problems alone or problems before examples](../claims/worked-examples-with-practice-improve-transfer.md) [+S]
- *For whom: how does the benefit change with prior knowledge?* [Worked-example guidance becomes less effective as learner expertise increases.](../claims/worked-examples-less-effective-with-expertise.md) [~S]
- *Should support be withdrawn, and in what order?* [Fading worked steps improves near transfer over fixed example-problem pairs, while the idea that fading hands responsibility to the learner is a concept that studies have not isolated](../claims/fading-support-promotes-transfer-of-responsibility.md) [+M]

## Related Elements
- [Worked Examples](worked-examples.md) — procedural information instantiated in a fully worked demonstration
- [Practice](practice.md) — the application context in which guided steps become fluent, automated routines
- [Fading](fading.md) — the mechanism for withdrawing procedural support as expertise grows
- [Demonstration](demonstration.md) — the observed counterpart; procedural information is the same guidance in text or diagram form
- [Part-Task Practice](part-task-practice.md) — repetitive practice of recurrent task components to automation

## Patterns That Use This Element
- [Four-Component Instructional Design](../patterns/4cid-four-component-instructional-design.md) — procedural information is one of the four components, supporting recurrent task aspects
- [Cognitive Load Theory](../theories/cognitive-load-theory.md) — just-in-time guidance manages intrinsic load during task performance
- [Gagné's 9 Events](../patterns/gagnes-9-events-of-instruction.md) — "provide learning guidance" and "eliciting performance" events

## Examples

**[4C/ID in statistics instruction](https://www.4cid.org)** — Kester, Kirschner, and van Merriënboer's experiments presented procedural "how-to" information just before learners performed each recurrent step of statistical analyses, improving performance over presenting the same information as a pre-task block.

**[Duolingo](https://www.duolingo.com)** — Grammar tips and inline hints deliver procedural rules at the moment a pattern first appears in an exercise, then withdraw them as items are mastered.

**[Microsoft Office contextual help / Clippy-style task guidance](https://support.microsoft.com)** — Step-by-step task instructions surfaced within the application at the point of need, a classic performance-support implementation of just-in-time procedural information.
- [Start with simple video analyses and a hands-on primer activity to reduce cognitive load before the performance task](../strategies/simple-videos-primer-activity-cognitive-load-strategy.md)
- [Deliver sequential, step-by-step feedback addressing one error at a time to support cognitive load management](../strategies/sequential-stepwise-feedback-cognitive-load.md)

## Key Sources
- van Merriënboer, J. J. G., Clark, R. E., & de Croock, M. B. M. (2002). Blueprints for complex learning: The 4C/ID-model. *Educational Psychology Review, 14*(1), 57–71.
- Kester, L., Kirschner, P. A., & van Merriënboer, J. J. G. (2004). Timing of information presentation in learning statistics. *Instructional Science, 32*(1), 31–52. [doi:10.1023/b:truc.0000024191.27560.e3](https://doi.org/10.1023/b:truc.0000024191.27560.e3)
- Sweller, J., & Cooper, G. A. (1985). The use of worked examples as a substitute for problem solving in learning algebra. *Cognition and Instruction, 2*(1), 59–89. [doi:10.1207/s1532690xci0201_3](https://doi.org/10.1207/s1532690xci0201_3)
- van Merriënboer, J. J. G., & Kirschner, P. A. (2018). *Ten steps to complex learning* (3rd ed.). Routledge.