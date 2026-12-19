---
type: element
id: analogy-mapping
title: "Analogy Mapping"
description: "Explicitly map each feature or relation of an analog onto the corresponding part of the target concept."
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-12-15
---

# Analogy Mapping

> **Element** · [All elements](index.md)
> **Evidence** · 11 claims (7 for, 3 mixed, 1 against) · 5 studies (3 causal, 1 qualitative, 1 theoretical), `q2`–`q3` · 0 of 5 report an effect size · 11 claims rest on one study

## Description

Analogy mapping is the step where learners, or the instructor with the learners, lay out explicitly which part of a familiar analog corresponds to which part of the target concept. Both objects and relations are mapped. A typical result is a two-column table or a labelled diagram: the "game piece" or "story character" on one side, the formal state, quantity, operation or rule on the other. It also records which analog features have no counterpart and where the analogy stops working. Without this step, learners may enjoy an analog without ever using it to reason about the target.

In the patterns that use it, the element sits after the analog has been presented or enacted. In teaching-with-analogies it is the "feature mapping" step. In analog-enactment-game it is the debrief step "map to formalism", where each game element and event is assigned its formal counterpart (state, observable, operation, probability rule). The element is general: the analog can be a story, a game, a physical model or a generated analogy, and the target can be any concept with relational structure. What matters is that the mapping is stated, not left for learners to infer.

## Design Implications

### Context

#### Requirements

- An analog that learners already understand, and a target whose relational structure (not just surface features) is known to the designer. The designer should prepare a reference mapping in advance, including expected mismatches.
- A way to externalise the mapping, such as a table, a labelled diagram or a worksheet, so each correspondence can be inspected and corrected. This is a proposal; no claim in this wiki tests a particular format.
- A prior comparison or joint-interpretation activity before learners list correspondences. A [claim on correspondence-alone](../claims/correspondence-alone-insufficient.md) [+M] found that listing correspondences alone did not yield quality alignment, while joint interpretation plus correspondence yielded more correct correspondences.
- Time to name where the analogy breaks down. In one qualitative study, [students audited generated analogies](../claims/students-audit-genai-analogy-structural-correspondence.md) [+M] by flagging specific structural mismatches, which suggests mapping gives learners something concrete to critique.

#### Constraints

- Telling learners to make the analogy does not guarantee they can. In a recitation-class study, [only 35% solved the isomorphic friction problem](../claims/explicit-analogy-instruction-insufficient-friction.md) [-M] even when explicitly asked to use a worked tension problem. Scaffold the mapping (provide a partial table, ask for specific pairs) rather than only instructing it. The scaffolding is a proposal; no claim here tests it.
- A theoretical review reports that [isomorphism has a greater impact on mapping than on access, whereas semantic similarity has relatively greater impact on access than on mapping](../claims/semantic-similarity-greater-impact-on-access-than-mapping.md) [~M]. That comparison is between access and mapping. It does not show how structure and surface resemblance compare within mapping. As a proposal, check the structural fit of a candidate analog in the reference mapping before using it; no claim here tests this.
- Informal observation reported in a theory paper suggests that, on semantically empty analogies, people [re-represent the analogs and test correspondences serially](../claims/humans-re-represent-unnatural-analogies-serially.md) [~M]. The claim does not address how long mapping takes. As a proposal, structure the mapping task so learners can work through correspondences one at a time, and pilot the timing for your own analog and target.
- Getting the analog to mind is a separate problem from mapping it. In a cited retrieval study, [same-domain analogs were retrieved far more readily](../claims/domain-similar-analogs-retrieved-more-readily.md) [~M], yet generating the solution once the analog was cued was equally high for same- and different-domain analogs. Because the analog is supplied, mapping is the step to design for, not retrieval.
- No claim in this wiki tests a whole-class debrief table, or enacted-game elements mapped to formal objects. Those uses are proposals extrapolated from the evidence above.

### Target Learners

- Learners who have the analog domain well in hand but lack a formal schema for the target (novices in physics, probability, computing, formal systems).
- Learners who would otherwise treat the analogy as an illustration and not use it to make predictions.
- The cited studies mostly involve undergraduate-level learners. Other age groups are untested here.

### Target Learning Goals

- Build a relational schema for the target concept by aligning it to a known structure.
- Explain why each formal element exists by pointing to its analog counterpart, and judge where the analogy fails.
- Transfer the structure to new problems. Comparing [two analogs](../claims/two-analogs-induce-schema-predicting-transfer.md) [+M] led subjects to derive a problem schema as an incidental product, and induced-schema quality predicted transfer. Comparing [multiple remote analogs under structure-highlighting questions](../claims/schema-induction-facilitates-remote-transfer.md) [+M] preceded spontaneous transfer after a one-week delay in the cited study.

### Affordances

- Makes relational correspondences explicit, which supports [analogical reasoning](../principles/analogical-reasoning.md) as a deliberate act and not a vague sense of similarity.
- Pairs a concrete case with its formal counterpart, in line with [example-rule coordination](../principles/example-rule-coordination.md). A mapping table links the instance to the rule.
- Organises the target around a familiar structure, which supports [knowledge organization](../principles/knowledge-organization.md). A table or diagram can serve as a [graphic organizer](../principles/graphic-organizers.md).
- Activates prior knowledge by using the analog as the retrieval hook ([cognitive activation](../principles/cognitive-activation.md)).
- Pairing the mapping with joint comparison has some support. In a controlled experiment, [joint interpretation plus correspondence raised similarity ratings](../claims/joint-corr-higher-similarity.md) [+M], and it led learners to [list differences more causally relevant to the shared structure](../claims/joint-corr-deeper-differences.md) [+M] than a no-task control did. In descriptions, [comparison participants used more heat-transfer schema terms](../claims/comparison-schema-term-use.md) [+M].
- Graphic formats may add dual-coding value (see [dual coding](../principles/dual-coding.md)). This is a proposal, and no claim here tests it.

### Claims

- [Correspondence listing alone](../claims/correspondence-alone-insufficient.md) [+M]: joint interpretation plus correspondence produced more correct correspondences than correspondence listing alone, so mapping should follow comparison.
- [Joint interpretation plus correspondence and similarity](../claims/joint-corr-higher-similarity.md) [+M]: these participants rated the two scenarios as more similar than noncomparing participants did.
- [Deeper differences](../claims/joint-corr-deeper-differences.md) [+M]: the same condition listed differences more causally relevant to the common structure than control did.
- [Schema-term use](../claims/comparison-schema-term-use.md) [+M]: comparison conditions used more of the key schema terms in their scenario descriptions.
- [Explicit instruction is not enough](../claims/explicit-analogy-instruction-insufficient-friction.md) [-M]: only 35% solved the isomorphic problem even when told to make the analogy.
- [Structural audit by students](../claims/students-audit-genai-analogy-structural-correspondence.md) [+M]: students judged analogies by structural correspondence and flagged specific mapping breakdowns.
- [Isomorphism and mapping versus access](../claims/semantic-similarity-greater-impact-on-access-than-mapping.md) [~M]: isomorphism has a greater impact on mapping than on access, while semantic similarity has relatively greater impact on access than on mapping.
- [Serial correspondence testing](../claims/humans-re-represent-unnatural-analogies-serially.md) [~M]: people may re-represent semantically empty analogies and test correspondences serially.
- [Access versus transfer](../claims/domain-similar-analogs-retrieved-more-readily.md) [~M]: retrieval difficulty and post-access use of the analog are dissociable.
- [Two analogs induce a schema](../claims/two-analogs-induce-schema-predicting-transfer.md) [+M]: comparing two analogs led to schema derivation, and schema quality predicted transfer.
- [Remote analogs and delayed transfer](../claims/schema-induction-facilitates-remote-transfer.md) [+M]: comparing several remote analogs under structure-highlighting questions preceded spontaneous transfer after a one-week delay.

## Related Elements

- [Analogies](../elements/analogies.md): supplies the analog that gets mapped.
- [Analogies and prior knowledge activation](../elements/analogies-and-prior-knowledge-activation.md): the retrieval step that precedes mapping.
- [Metaphors](../elements/metaphors.md): a looser comparison whose implied mapping can be made explicit.
- [Comparing Cases](../elements/comparing-cases.md): the joint-comparison activity that supports good correspondences.
- [Concept Map](../elements/concept-map.md) and [Concept Mapping](../elements/concept-mapping.md): related representational formats for laying out structure.
- [Elaboration](../elements/elaboration.md) and [Generative Processing](../elements/generative-processing.md): learners produce the correspondences themselves.
- [Transfer Tasks](../elements/transfer-tasks.md) and [Application of Knowledge](../elements/application-of-knowledge.md): check whether the mapped structure is used on new problems.
- [Advance Organizers](../elements/advance-organizers.md) and [Case Study](../elements/case-study.md): other ways to frame a target or supply a concrete source.

## Examples
- Patterns that use this element are listed in the reverse index.

## Key Sources
- Kenneth J. Kurtz, Chun-Hui Miao, and Dedre Gentner. (2001). Learning by Analogical Bootstrapping. The Journal of the Learning Sciences, 10(4). https://doi.org/10.1207/s15327809jls1004new_2
- John E. Hummel and Keith J. Holyoak. (1997). Distributed Representations of Structure: A Theory of Analogical Access and Mapping. Psychological Review, 104(3), 427-466. https://psycnet.apa.org/record/1997-04507-004
- Shih-Yin Lin and Chandralekha Singh. (2016). Challenges in Analogical Reasoning. Department of Physics and Astronomy, University of Pittsburgh. Originally published 2008. [doi:10.48550/arXiv.1602.06423](https://doi.org/10.48550/arXiv.1602.06423)
- structural-audit
- Gick, M. L., & Holyoak, K. J. (1983). Schema Induction and Analogical Transfer. Cognitive Psychology, 15, 1-38. https://doi.org/10.1016/0010-0285(83)90002-6
