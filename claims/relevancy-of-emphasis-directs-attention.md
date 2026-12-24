---
type: claim
title: "Test scores follow whether relevant or irrelevant text is underlined, though in one of the two studies recorded here irrelevant underlining hurt only when students did it themselves"
status: review
generated:
  by: claude/unspecified
  at: 2026-12-24
evidence_strength: moderate
newest_evidence: 1985
source_checked: 2026-12-24
sources:
  - id: nist-1985
    resource: "https://eric.ed.gov/?id=ED265520"
    title: "Nist, S. L., & Hogrebe, M. C. (1985). The Effects of High and Low Relevant Text Underlining on Test Performance. [ERIC ED265520](https://eric.ed.gov/?id=ED265520)"
    author: "Nist, S. L., & Hogrebe, M. C."
    q: 3
    i: 3
    n: 67
    kind: causal
    rigour: "?"
  - id: nist-1985-2
    resource: "https://eric.ed.gov/?id=ED265520"
    title: "Nist, S. L., & Hogrebe, M. C. (1985). The Effects of High and Low Relevant Text Underlining on Test Performance. [ERIC ED265520](https://eric.ed.gov/?id=ED265520)"
    author: "Nist, S. L., & Hogrebe, M. C."
    q: 3
    i: 2
    n: 67
    kind: causal
    rigour: "?"
  - id: smart-bruning-1973
    resource: "https://eric.ed.gov/?id=ED102502"
    title: "Smart & Bruning 1973"
    q: 3
    i: 3
    n: 150 undergraduate women, 30 a group
    kind: causal
    rigour: 2
id: relevancy-of-emphasis-directs-attention
---

# Test scores follow whether relevant or irrelevant text is underlined, though in one of the two studies recorded here irrelevant underlining hurt only when students did it themselves

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies (3 entries) · 2 causal `r2` · `q3` · `i2`–`i3`
> **Currency** · newest study 1985 · checked against its sources 2026-12-24 (automated, 3 of 3 entries) · not reviewed by a person

Emphasis cues such as underlining do not simply boost learning overall — they shift attention toward whatever is emphasized, so test performance follows the *relevancy* of the marked material rather than the mere presence of marking.

## Subclaims

`q3 i3` Students given text with high-relevant material emphasized scored higher on questions about that material than students given text with low-relevant material emphasized. [→ Nist 1985](#nist-1985)

`q3 i2` Students given text with low-relevant material emphasized scored higher on questions about that material than students given text with high-relevant material emphasized; neither differed significantly from a control group that did its own marking. [→ Nist 1985 (2)](#nist-1985-2)
`q3 i3` Underlining relevant words led to higher scores than underlining irrelevant words, but mainly when readers did the underlining; experimenter underlining of irrelevant words did not reliably lower scores. [→ Smart & Bruning 1973](#smart-bruning-1973)

## Evidence

Primary evidence link: https://eric.ed.gov/?id=ED265520

### Nist 1985

Nist, S. L., & Hogrebe, M. C. (1985). The Effects of High and Low Relevant Text Underlining on Test Performance. [ERIC ED265520](https://eric.ed.gov/?id=ED265520)

`q3 · randomised experiment, conference paper (National Reading Conference 1985), not pre-registered` · `i3 · large effect, η² = .21` · `n=67` · `causal · r?`

Sixty-seven college freshmen read text passages with [underlining](../principles/annotating.md) applied to either high-relevant or low-relevant content, then completed a test with questions matched to both relevancy levels. A weighted-means ANOVA showed a significant main effect for relevancy on the high-relevant score, F(1, 49) = 13.56, p < .01, with eta-squared .21 (by the authors' binomial effect size display, 73% of the high-relevant group scored above the median on high-relevant questions against 27% of the low-relevant group): learners performed better on high-relevant questions when that material was the emphasized content. The pattern demonstrates that emphasis directs attention to the marked material, and test performance tracks what was marked.

### Nist 1985 (2)

Nist, S. L., & Hogrebe, M. C. (1985). The Effects of High and Low Relevant Text Underlining on Test Performance. [ERIC ED265520](https://eric.ed.gov/?id=ED265520)

`q3 · randomised experiment, conference paper (National Reading Conference 1985), not pre-registered` · `i2 · medium effect, η² = .12` · `n=67` · `causal · r?`

In the same study, the main effect for relevancy was also significant for the low-relevant score, F = 6.98, p < .05 (the prose prints F(1, 40); Table 4 prints F(1, 49) = 6.9759), with eta-squared .12 (67% of the low-relevant group above the median on low-relevant questions against 33% of the high-relevant group). Learners scored higher on low-relevant questions when the low-relevant material was the emphasized content. Together with the high-relevant result, scores were higher on whichever material was emphasized than when the other material was. This is a contrast between the two kinds of emphasis, not a gain over no emphasis: the control group, who generated their own marking on unmarked text, did not differ significantly from the emphasis conditions on any score. That the effect is symmetric, of equal size regardless of the material's instructional importance, is not shown by the two F tests printed (unsourced on this page).

### Smart & Bruning 1973

Smart, K. L., & Bruning, J. L. (1973, August). *An examination of the practical import of the von Restorff effect* [Paper presentation]. Annual Meeting of the American Psychological Association, Montreal, Quebec, Canada. [https://eric.ed.gov/?id=ED102502](https://eric.ed.gov/?id=ED102502)

`q3 · 2 x 2 experiment, conference paper` · `i3 · large effect, eta = .462 for relevance (.21 when squared)` · `n=150 undergraduate women, 30 a group` · `causal · r2`

At Ohio University, 150 women undergraduates read a 700-word passage in one of five conditions: relevant or irrelevant words underlined, either by the experimenter or by the reader, or no underlining. Relevant words were the answers to the test questions. On a thirty-item multiple-choice test given at once and again after rereading, relevant underlining led to higher scores overall, F = 31.32, p < .001. That came mainly from readers who underlined irrelevant words themselves; when the experimenter had done the underlining, the relevant and irrelevant groups did not differ reliably. Attention was not measured.

> "A Duncan's Multiple-Range Test showed that the S-R, E-R, and E-I groups all differed significantly from the S-I condition,but did not differ from each other."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does it matter what is marked, and who marks it (learner or instructor)?* This table gathers the studies behind this claim and the 10 narrower claims that bear on it: **12 distinct studies** (9 causal, 2 review, 1 quant-synthesis), `q2`–`q4`, 7 of 12 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| Nist 1985 | q3 · causal · r? | i3 · large effect, η² = .21; i2 · medium effect, η² = .12; i? | this claim; [Evidence on whether underlining a text yourself beats reading a pre-underlined one is mixe](experimenter-underlining-effective-as-student-underlining.md) (qualifies) |
| Smart & Bruning 1973 | q3 · causal · r2 | i3 · large effect, eta = .462 for relevance (.21 when squared) | this claim |
| Mutlu-Bayraktar 2018 | q2 · causal · r1 | i? | [The change on the object being verbally described was the most detected change, seen by 10](signalled-and-cued-object-change-most-detected.md) (supports); [Among two objects with the same signalling, participants focused more on the arrow-cued ob](cueing-outcompetes-signalling-alone-for-attention.md) (supports); [Change in the most-focused central object was detected at a low rate (41.66%) unless it wa](central-object-change-detection-low-without-cueing.md) (supports); [In a multimedia animation, participants focused more on signalled objects and detected few](signalling-focuses-attention-reduces-change-detection-elsewhere.md) (qualifies) |
| [Yow 2019](https://doi.org/10.1177/2332858419878126) | q3 · causal · r1 | i3; i2 | [Audio narration with finger-tracking animation directs bilingual preschoolers' attention t](enhancing-features-direct-attention-dual-language-e-books.md) (supports); [The attention-guiding effect of narration-plus-animation is phase-dependent: children look](animation-phase-dependent-attention-to-print.md) (qualifies) |
| Schnell & Rocchio 1974 | q2 · causal · r1 | i? | [Evidence on whether underlining a text yourself beats reading a pre-underlined one is mixe](experimenter-underlining-effective-as-student-underlining.md) (qualifies) |
| [Dunlosky et al. 2013](https://doi.org/10.1177/1529100612453266) | q3 · review · r3 | i? | [Highlighting shows low utility for improving learning outcomes](highlighting-low-utility.md) (counts against) |
| [Roy et al. 2021](https://doi.org/10.1145/3406522.3446025) | q3 · causal · r2 | i? | [Highlighting shows low utility for improving learning outcomes](highlighting-low-utility.md) (counts against) |
| [Richard E. Mayer 2008](https://doi.org/10.1037/0003-066x.63.8.760) | q3 · review · r2 | i2 | [Signaling principle: highlighting essential words improves transfer from multimedia lesson](signaling-principle-mayer-2008.md) (supports) |
| [Beege et al. 2021](https://doi.org/10.1007/s10339-020-01002-5) | q3 · causal · r2 | i1 · small effect on transfer, partial η2 = .05 | [Signaling principle: highlighting essential words improves transfer from multimedia lesson](signaling-principle-mayer-2008.md) (supports) |
| [Xie et al. 2017](https://doi.org/10.1371/journal.pone.0183884) | q4 · quant-synthesis · r3 | i1 · small effect on transfer, d = 0.34 | [Signaling principle: highlighting essential words improves transfer from multimedia lesson](signaling-principle-mayer-2008.md) (supports) |
| [Désiron et al. 2021](https://doi.org/10.3389/fpsyg.2020.592509) | q3 · causal · r2 | i2 · medium effect on global inference questions in Experiment 1, partial η2 = 0.065 | [Signaling principle: highlighting essential words improves transfer from multimedia lesson](signaling-principle-mayer-2008.md) (supports) |
| [Rickards 1979](https://doi.org/10.1007/bf00054983) | q3 · causal · r? | i? | [Ten-year-old readers predominantly underline subordinate passage details rather than super](children-underline-subordinate-details-not-superordinate-material.md) (qualifies) |
<!-- synthesis:end -->

## Discussion

**Attention follows marking, not importance.** The two findings combine into a single mechanism: emphasis acts as an [attention](../elements/attention.md) cue, and learners allocate study time and processing to cued content. This is double-edged. Marking the *right* content scaffolds selective attention and improves outcomes; marking the *wrong* content misdirects attention away from what matters, producing the same measurable shift toward trivial material. This aligns with the broader coherence finding that irrelevant material hurts learning — see [Irrelevant material hurts learning (coherence principle).](../claims/coherence-principle-irrelevant-material-hurts-learning.md) [+M]

**Design implication.** The relevancy of instructor-provided emphasis is a design decision with direct assessment consequences. Textbook highlighting, slide emphasis, and pre-annotated readings should mark content that maps onto intended learning outcomes, not decorative or incidental detail. For learner-generated marking, the quality of what students choose to underline matters as much as the act of marking — see [Annotating improves learning.](../claims/annotating-improves-learning.md) [+M]

**Boundary conditions.** Both subclaims rest on one experiment with 67 college freshmen reading expository text with underlining as the emphasis device. Generalization to other marking formats (bolding, color), other populations, and longer or more complex texts is not yet established. The study is a conference paper, and outcomes were measured immediately; durability of the attention-shift effect over delay is untested here.

Both experiments found that what is underlined matters for test scores. They differ on emphasis supplied to the reader, the case most designs involve. Nist and Hogrebe found that scores followed the material marked for students, while Smart and Bruning found no reliable difference between relevant and irrelevant underlining done by the experimenter. Their test asked only about the relevant words. Attention is an inference in both studies, since neither measured it.

## Related Claims

- [Coherence Principle Irrelevant Material Hurts Learning](coherence-principle-irrelevant-material-hurts-learning.md) — the general claim this finding bears on, with the studies behind it

- [Annotating improves learning.](../claims/annotating-improves-learning.md) — learner-generated marking interacts with the relevancy of what is marked
- [Irrelevant material hurts learning (coherence principle).](../claims/coherence-principle-irrelevant-material-hurts-learning.md) — emphasis on low-relevant content is a form of irrelevant material competing for attention
- [Chunking reduces working memory load.](../claims/chunking-reduces-working-memory-load.md) — selective emphasis helps learners chunk the most relevant content first
- [Von Restorff effect and text marking.](../theories/von-restorff-effect-text-marking.md) — distinctiveness of marking underlies the attention shift
- [Highlighting shows low utility for improving learning outcomes](highlighting-low-utility.md) — related
- [Prior knowledge is not significantly related to test performance in this sample](prior-knowledge-not-related-to-performance.md) — related
- [Students' prior knowledge about a topic impacts their understanding of text as they read](prior-knowledge-impacts-text-understanding.md) — related
- [Ten-year-old readers predominantly underline subordinate passage details rather than superordinate conceptual material, even when conceptual postquestions focus attention on topic sentences](children-underline-subordinate-details-not-superordinate-material.md) — related
- [Pre-reading relevance instructions did not change reading time on sentences targeted by the questions](no-reading-time-difference-targeted-sentences.md) — related
- [Evidence on whether underlining a text yourself beats reading a pre-underlined one is mixed: one college experiment found no significant difference, and one high school study found an advantage on an immediate test only](experimenter-underlining-effective-as-student-underlining.md) — related
- [Signaling principle: highlighting essential words improves transfer from multimedia lessons](signaling-principle-mayer-2008.md) — a broader claim this one bears on
- [Audio narration with finger-tracking animation directs bilingual preschoolers' attention to the target-language print in dual-language e-books, including the nondominant language](enhancing-features-direct-attention-dual-language-e-books.md) — a narrower finding that bears on this claim
- [Recall of passage details is most depressed when children receive both underlining and conceptual postquestions](underlining-plus-postquestions-most-depress-detail-recall.md) — related
- [Structuring worked examples to emphasize subgoals, via labels or visual segmentation, enhances transfer to novel problems](subgoal-labels-worked-examples-transfer.md) — a narrower finding that bears on this claim
- [Engagement via annotation (underlining, highlighting, notes) shows no significant effect on comprehension](annotation-engagement-no-comprehension-effect.md) — related
- [Interviewed learners found object highlighting helpful for IVR operation, while some high-prior-knowledge learners reported text annotations interrupted their thinking](ivr-signal-qualitative-learner-views.md) — related