---
type: claim
title: Static self-explanation prompts in the Geometry Cognitive Tutor produced greater gains on Reason and Not Enough Info test items than problem-solving practice alone
description: Static self-explanation prompts in the Geometry Cognitive Tutor produced greater gains on Reason and Not Enough Info test items than problem-solving practice alone
id: self-explanation-prompts-geometry-tutor-robust-learning
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 2019
sources:
  - id: koedinger-2009
    resource: "https://doi.org/10.4324/9780203876428-29"
    title: "Koedinger, K. R., Aleven, V., Roll, I., & Baker, R. (2009). In vivo experiments on whether supporting metacognition in intelligent tutoring systems yields robust learning. In *Handbook of Metacognition in Education*. Routledge. [doi:10.4324/9780203876428-29](https://doi.org/10.4324/9780203876428-29)"
    author: "Koedinger, K. R., Aleven, V., Roll, I., & Baker, R."
    q: 3
    i: "?"
    kind: causal
    rigour: 2
  - id: fabic-et-al-2019
    resource: "https://doi.org/10.1007/s40593-019-00184-0"
    title: "Fabic, G. V. F., Mitrovic, A., & Neshatian, K. (2019). Evaluation of Parsons Problems with Menu-Based Self-Explanation Prompts in a Mobile Python Tutor. *International Journal of Artificial Intelligence in Education, 29*(4), 507-535. [https://doi.org/10.1007/s40593-019-00184-0](https://doi.org/10.1007/s40593-019-00184-0)"
    author: "Fabic, G. V. F., Mitrovic, A., & Neshatian, K."
    q: 3
    i: 2
    n: 63 programming students analysed (29 with prompts, 34 without)
    kind: causal
    rigour: 2
---

# Static self-explanation prompts in the Geometry Cognitive Tutor produced greater gains on Reason and Not Enough Info test items than problem-solving practice alone

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 2 causal `r2` · `q3` · `i2` medium · n=63 programming students analysed (29 with prompts, 34 without)
> **Currency** · newest study 2019 · 1 of 2 entries checked against their sources (automated) · not reviewed by a person

## Subclaims
`q3 i?` Students who explained their steps with the tutor showed greater gains on Reason items and Not Enough Info transfer items than students who only solved problems. [→ Koedinger 2009](#koedinger-2009)
`q3 i2` In a smartphone Python tutor, menu-based self-explanation prompts gave higher normalised gains overall and on conceptual questions than the same practice without prompts, but raw post-test scores did not differ reliably. [→ Fabic et al. 2019](#fabic-et-al-2019)

## Evidence

### Koedinger 2009

Koedinger, K. R., Aleven, V., Roll, I., & Baker, R. (2009). In vivo experiments on whether supporting metacognition in intelligent tutoring systems yields robust learning. In *Handbook of Metacognition in Education*. Routledge. [doi:10.4324/9780203876428-29](https://doi.org/10.4324/9780203876428-29)

`q3 · i?` · `causal · r2`

In vivo classroom experiment comparing an Explanation Condition of the Geometry Cognitive Tutor against the standard Problem Solving Condition, with pre- and post-tests on three item types. The explanation group showed "greater gains with respect to Not Enough Info items and with Reason items"; no effect size is printed.

> "We found that students who had explained their steps during their work with the tutor showed greater gains with respect to Not Enough Info items and with Reason items than the students who solved problems without explaining their steps"

### Fabic et al. 2019

Fabic, G. V. F., Mitrovic, A., & Neshatian, K. (2019). Evaluation of Parsons Problems with Menu-Based Self-Explanation Prompts in a Mobile Python Tutor. *International Journal of Artificial Intelligence in Education, 29*(4), 507-535. [https://doi.org/10.1007/s40593-019-00184-0](https://doi.org/10.1007/s40593-019-00184-0)

`q3 · randomised experiment` · `i2 · medium effect on normalised gain, d = 0.493; raw post-test scores did not differ reliably` · `n=63 programming students analysed (29 with prompts, 34 without)` · `causal · r2`

Seventy volunteers from introductory programming or computing courses at two universities were randomly assigned to a smartphone Python tutor with or without menu-based self-explanation prompts; 63 were analysed. They used the tutor for about an hour and took a post-test straight afterwards. The group with prompts finished fewer problems (13.2 against 14.4) but had higher normalised gains overall (d = 0.493) and on conceptual questions (d = 0.556). Raw post-test scores (77.91% against 72.60%) did not differ significantly, and gains on procedural questions did not differ. The subject was programming, not geometry, and the test had no items asking students to give reasons or to spot missing information.

> "The experimental group had significantly higher normalized gains for all questions (U = 348, p = .046). Furthermore, the normalized gain for conceptual questions of those who self-explained was also significantly higher (U = 334, p = .028)."

## Discussion

A study by another group, in a Python tutor, also found that prompts helped conceptual gains more than procedural ones while students completed fewer problems. It does not confirm the geometry result: the subject, the students and the test differ, and the advantage appeared in normalised gains but not in raw post-test scores. A wiki claim from a study of children at equal practice time reports no benefit of self-explanation over extra problems, so the effect may depend on the tutor, the learners and the kind of test item. Other studies on this question were found but could not be read in full, so they are not weighed here: McEldoon et al. (2012); Mitrović (2005); Nagashima et al. (2020).

## Related Claims
- [Self-explaining worked examples improve declarative knowledge of CDR strategies more than solving problems](worked-examples-improve-cdr-declarative-knowledge.md) — a narrower finding that bears on this claim
- [A probability textbook revised with worked examples raised probabilistic reasoning more than the standard textbook, mainly for students with weaker proportional reasoning](worked-example-textbook-improves-probability-learning.md) — related
- [Self-explanation support produced no significant difference in Answer-item post-test performance even though the explanation condition completed only half as many problems](answer-items-no-difference-self-explanation-tutor.md) — related
- [Prompting learners to self-explain improves understanding and problem solving on immediate tests by a moderate average amount, with little evidence yet on delayed or classroom gains.](self-explanation-improves-conceptual-understanding.md) — a broader claim this one bears on
- [Self-explanation effects hold on far-transfer but not near-transfer questions in a geometry classroom study](self-explanation-far-transfer-geometry-classroom.md) — related
- [Help Tutor metacognitive instruction produced no domain-level geometry learning gains and no lasting help-seeking procedural knowledge](help-tutor-no-domain-learning-gains.md) — related
- [Tutor-based practice produced greater learning gains than paper-based practice on matched problem sets](tutor-practice-greater-learning-gains-than-paper.md) — related
- [Learning from examples depends on the explaining mode: prompting principle-based self-explanations and guided comparison of examples improves transfer](examples-facilitate-explaining.md) — related
- [Galperin-based geometry instruction enabled poorly performing sixth graders to identify geometric items correctly, with 93% giving conceptual explanations](galperin-geometry-concept-teaching-experiment.md) — related
- [RelLab's frame-switching simulation supports student reasoning beyond static event diagrams and improved concept-question performance](rellab-frame-switching-supports-reasoning.md) — related
- [A worked-example intervention in regular high-school science classrooms yields significant and practically relevant gains in procedural and conceptual knowledge of USS and OMR, including near and far transfer, relative to a conventional-task control group](worked-examples-improve-uss-omr-knowledge.md) — related
- [Adding self-explanation prompts to tutored practice, without extra time, was reported to produce greater explanation ability and conceptual transfer (Aleven & Koedinger, 2002)](self-explanation-prompts-improve-transfer.md) — related
- [Self-explanation prompts did not improve learning more than solving additional practice problems at equal time on task](self-explanation-no-benefit-over-extra-practice.md) — reports the opposite
- [Children rarely gave conceptual rationales in their self-explanations, which the author offers as a reason self-explanation did not improve conceptual knowledge](self-explanations-rarely-conceptual.md) — related
- [In Experiment 1, geometry students required to explain their steps with a Cognitive Tutor improved significantly more from pretest to post-test than students in a Problem-Solving condition](self-explanation-cognitive-tutor-experiment1-gains.md) — possibly the same claim (merge candidate)
- [In Experiment 2, with time on task controlled by a 7-hour limit, the Explanation condition showed a marginally significant learning-gain advantage, concentrated on Reason and Not Enough Info items](self-explanation-cognitive-tutor-experiment2-time-controlled.md) — possibly the same claim (merge candidate)
- [Self-explanation during practice improves transfer to novel problems, with one experiment showing threefold better final test performance](self-explanation-improves-transfer-performance.md) — related
- [Metacognitive instruction improved far transfer on a delayed conceptual physics test](metacognitive-instruction-far-transfer-fci.md) — a narrower finding that bears on this claim
- [No condition differences at posttest on problem-solving skills practiced in the tutor](no-condition-differences-practiced-skills-posttest.md) — reports the opposite
- [Solving problems produced better learning than answering reflection questions about the same examples](problem-solving-beats-reflection-questions.md) — reports the opposite
- [Among the upper half of learners in each condition, prompted self-explanation and analogical comparison of worked examples each gave higher multiple-choice conceptual scores than reading worked examples in classroom physics](self-explanation-analogy-conceptual-gains-classroom-physics.md) — related
- [College students who generated more self-explanations while studying worked-out problems solved more transfer problems than those who generated few (the self-explanation effect)](self-explanation-effect-transfer-worked-examples.md) — related
- [Both groups using a Python tutor improved on harder-to-guess questions; the group given self-explanation prompts scored higher at post-test, but the printed effect on normalized gains was slightly negative (d = -0.263)](se-prompts-harder-to-guess-questions.md) — another result from the Python tutor study proposed here
