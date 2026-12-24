---
type: element
id: analogy-breakdown
title: "Analogy Breakdown"
description: "Show where an analogy fails so that learners do not overextend it."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# Analogy Breakdown

> **Element** · [All elements](index.md)
> **Evidence** · 9 claims (4 for, 3 mixed, 2 against) · 7 studies (3 causal, 3 qualitative, 1 associational), `q1`–`q3` · 0 of 7 report an effect size · 9 claims rest on one study

## Description

Analogy Breakdown is the step where the instructor, or the learners themselves, mark where an analogy stops matching its target. The source domain is set beside the target, and the features that map are separated from those that do not. Each place where the source would predict something false about the target is named. The element ends with a clear statement of where the analogy can still be relied on. It is the "boundary setting" step of the teaching-with-analogies pattern, which comes after the mapping has been built and used.

It matters because an analogy carries more than the intended relation. Learners may import surface features, extra properties or the wrong structure from the source. The wiki's evidence is thin here: one claim, resting on the authors' interpretation, says that [unsuccessful analogies may produce misunderstandings that become harmful misconceptions](../claims/unsuccessful-analogies-harmful-misconceptions.md) [+W]. No claim in this wiki tests an analogy-breakdown step directly, for example by comparing instruction with and without it. The design guidance below is therefore a proposal, built from claims about related phenomena.

## Design Implications

### Context

#### Requirements
- An analogy that has already been presented and mapped to the target. The breakdown needs a mapping to mark limits on.
- The instructor's own analysis of the mapping, covering which source features have no counterpart, which would predict wrongly, and which are merely surface. This is a proposal. No offered claim shows how to produce this list.
- Time after the mapping for learners to look at the limits, either by being told them or by finding them.
- A target-domain check, such as a problem, prediction or question, on which the analogy gives the wrong answer or no answer. This makes the limit visible and not just asserted. This is a proposal.

#### Constraints
- Stating the analogy, even with explicit instruction to use it, does not reliably lead learners to the intended structure. In one recitation study, [only 35% of students solved the isomorphic friction problem despite an explicit instruction to use the analogy](../claims/explicit-analogy-instruction-insufficient-friction.md) [-W]. A breakdown step should not assume the mapping itself is secure.
- Learners may reproduce the source solution and still not see the deep similarity. [Students reproduced the tension solution well but mostly failed to discern its similarity to the friction problem](../claims/analogy-alone-insufficient-discern-similarity.md) [-M]. Breakdown before the mapping is understood may only add confusion. This is a proposal about sequencing.
- Learners may not look for coherence between problems. The [coherence/expectations framework](../claims/coherence-expectations-analogy-failure.md) [~W] is a theoretical argument, not a tested result. It holds that students who expect no deep similarity fall back on memorized formulas and disregard the paired problem. Such learners may treat a list of limits as one more item to memorize.
- Visual or generated analogies can drop the constraint that defines the target. Educators in one focus group warned that [generated animations that fail to preserve key constraints risk pedagogical mismatch](../claims/anvil-pedagogical-mismatch-risk.md) [~M]. Breakdown has to be planned for each artifact and cannot be assumed.

### Target Learners
- Learners who have just worked with an analogy and could carry it too far, especially in a new domain where they have little prior knowledge to check it against.
- Learners who can compare structure well enough to critique a mapping. In one qualitative study, undergraduate computing students [flagged specific mapping breakdowns when evaluating GenAI analogies](../claims/students-audit-genai-analogy-structural-correspondence.md) [+M].
- Learners prone to matching on surface features. This is the same group the breakdown is meant to protect.

### Target Learning Goals
- State which relations of the analogy hold in the target and which do not.
- Avoid predictions that come from source features with no target counterpart.
- Tell structural correspondence from surface resemblance.
- Decide when to drop the analogy and rely on the target concept's own definition or rule.

### Affordances
- Separating mapped from unmapped features supports [Analogical Reasoning](../principles/analogical-reasoning.md), because the learner has to attend to structure and not to the source's appearance.
- A source-based prediction that fails in the target is a form of [Cognitive Disequilibrium](../principles/cognitive-disequilibrium.md). The proposal is to make the failure visible and then resolve it.
- Treating the limits as contrasting cases fits [Pairing Non-Examples with Examples](../principles/pairing-non-examples-with-examples.md): cases where the analogy applies sit beside cases where it does not.
- Asking learners to find the flaws themselves is a form of [Error Analysis](../principles/error-analysis.md). A prompt such as "where does this analogy mislead?" can also work as [Prompted Self-Explanation](../principles/prompted-self-explanation.md). Both are proposals.
- Tying the analogy's relations back to the target's rule supports [Example-Rule Coordination](../principles/example-rule-coordination.md).

### Claims
- [Unsuccessful analogies may produce misunderstandings that become harmful misconceptions](../claims/unsuccessful-analogies-harmful-misconceptions.md) [+W]: the authors' interpretation, not a tested result. It is the main rationale for marking an analogy's limits.
- [Reflection on a prediction failure moved students from structural recognition to boundary awareness](../claims/prediction-failure-reflection-builds-boundary-awareness.md) [+M]: a failed prediction followed by reflection led students to articulate limits of the structural correspondence. This is the closest evidence to a boundary-setting move, though it comes from an AI and line-graph lesson and not from a classic analogy.
- [Students audit analogies by structural correspondence and flag specific mapping breakdowns](../claims/students-audit-genai-analogy-structural-correspondence.md) [+M]: learners can locate where a source-target mapping fails, which supports having them find limits themselves.
- [Educators identify a pedagogical-mismatch risk when generated animations fail to preserve key constraints](../claims/anvil-pedagogical-mismatch-risk.md) [+M]: the Stack-as-pancakes example shows how an omitted constraint can make a property less salient. This is a concrete case of the limit a breakdown should name.
- [Case-by-Case students gave the common incorrect magnitude answer more often; the authors propose they matched surface features of the positive-charge case](../claims/cc-surface-feature-incorrect-magnitude-responses.md) [+M]: the Case-by-Case students gave that answer more often than the General Rule students. The authors read this as possible overextension from surface features, an interpretation the study did not measure directly.
- [Explicit analogy instruction was insufficient on the friction problem](../claims/explicit-analogy-instruction-insufficient-friction.md) [-W]: using an analogy cannot be assumed to follow from being told to.
- [Working through the analogical solution did not by itself lead students to discern the deep similarity](../claims/analogy-alone-insufficient-discern-similarity.md) [-M]: this supports securing the mapping before attending to its limits.
- [The coherence/expectations framework](../claims/coherence-expectations-analogy-failure.md) [~W]: a theoretical account of why analogies fail to transfer, which suggests learners may need to be taught to value consistency.
- [Students can exploit analogical reasoning only if a coherent curriculum has them value coherence](../claims/coherent-curriculum-value-coherence-recommendation.md) [~W]: a recommendation without a tested intervention. It suggests that modeling and assessing coherence may support any breakdown step.

## Related Elements
- [Analogies](../elements/analogies.md): the element whose limits this one marks.
- [Analogies and prior knowledge activation](../elements/analogies-and-prior-knowledge-activation.md): sets up the source that the breakdown later qualifies.
- [Non-Examples](../elements/non-examples.md): cases outside the boundary, comparable to cases where the analogy fails.
- [Erroneous Examples](../elements/erroneous-examples.md): a displayed wrong inference from the analogy can serve as the error to analyze.
- [Comparing Cases](../elements/comparing-cases.md): structures the side-by-side look at source and target.
- [Metaphors](../elements/metaphors.md): a related figurative device with limits of its own.
- [Elaboration](../elements/elaboration.md): learners can extend the mapping and its limits in their own words.
- [Provide guidance](../elements/provide-guidance.md): cues that direct attention to unmapped features.
- [Demonstration](../elements/demonstration.md): the instructor can show a failed source-based prediction.
- [Application of Knowledge](../elements/application-of-knowledge.md): a target problem where the analogy gives the wrong answer tests the boundary.
- [Case Study](../elements/case-study.md) and [Case-Based Learning](../elements/case-based-learning.md): contexts in which analogies are applied and their limits met.

## Examples
- Patterns that use this element are listed in the reverse index.

## Key Sources
- Shih-Yin Lin and Chandralekha Singh. (2017). Effect of Scaffolding on Helping Introductory Physics Students Solve Quantitative Problems Involving Strong Alternative Conceptions. [doi:10.48550/arXiv.1602.05697](https://doi.org/10.48550/arXiv.1602.05697)
- Noviello, Y., Birillo, A., Migut, G. (2026). ANVIL: Analogies and Videos for Lecturers. https://arxiv.org/abs/2605.16295 [doi:10.48550/arxiv.2605.16295](https://doi.org/10.48550/arxiv.2605.16295)
- Kuo, E., & Wieman, C. E. (2015). Seeking instructional specificity: an example from analogical instruction. [doi:10.1103/physrevstper.11.020133](https://doi.org/10.1103/physrevstper.11.020133)
- Shih-Yin Lin and Chandralekha Singh. (2016). Challenges in Analogical Reasoning. Department of Physics and Astronomy, University of Pittsburgh. Originally published 2008. [doi:10.48550/arXiv.1602.06423](https://doi.org/10.48550/arXiv.1602.06423)
- Li Li, Yu Cao. (2026). Awareness of Technological Isomorphism: Integrating AI into Elementary Mathematics Teaching on Data and Prediction, A Case Study of the Compound Line Graph. https://arxiv.org/abs/2606.09598 Originally published 2025. [doi:10.48550/arxiv.2606.09598](https://doi.org/10.48550/arxiv.2606.09598)
- Li Li, Yu Cao. (2025). Awareness of Technological Isomorphism: Integrating AI into Elementary Mathematics Teaching on Data and Prediction, A Case Study of the Compound Line Graph. https://arxiv.org/abs/2606.09598
- structural-audit
- Lindsey E. Richland, Osnat Zur, Keith J. Holyoak. (2007). Cognitive Supports for Analogies in the Mathematics Classroom. Science. https://doi.org/10.1126/science.1142103
