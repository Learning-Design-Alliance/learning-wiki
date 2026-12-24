---
type: claim
title: Retrieval Practice Improves Transfer
status: review
generated:
  by: claude/unspecified
  at: 2026-09-25
id: retrieval-practice-improves-transfer
evidence_strength: provisional
newest_evidence: 2018
source_checked: 2026-12-04
sources:
  - id: pan-rickard-2018
    resource: "https://doi.org/10.1037/bul0000151"
    title: "Pan, S. C., & Rickard, T. C. (2018). Transfer of test-enhanced learning: Meta-analytic review and synthesis. *Psychological Bulletin, 144*(7), 710–756. [doi:10.1037/bul0000151](https://doi.org/10.1037/bul0000151)"
    author: "Pan, S. C., & Rickard, T. C."
    q: 4
    i: 2
    n: 122 experiments (192 effect sizes, N=10,382)
    kind: quant-synthesis
    rigour: 2
  - id: butler-2010
    resource: "https://doi.org/10.1037/a0019902"
    title: "Butler, A. C. (2010). Repeated testing produces superior transfer of learning relative to repeated studying. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 36*(5), 1118–1133. [doi:10.1037/a0019902](https://doi.org/10.1037/a0019902)"
    author: Butler, A. C.
    q: 3
    i: "?"
    n: 4 experiments
    kind: causal
    rigour: "?"
---

# Retrieval Practice Improves Transfer

> **Claim** · [All claims](index.md)
> **Evidence** · 2 studies · 1 causal `r?`, 1 quant-synthesis `r2` · `q3`–`q4` · `i2` medium
> **Currency** · newest study 2018 · checked against its sources 2026-12-04 (automated, 2 of 2 entries) · not reviewed by a person

Practicing retrieval of learned material (rather than rereading or restudying) improves learners' ability to apply that knowledge to new problems and contexts, not just to recall it verbatim.

## Subclaims

`q4 i2` Across 192 transfer effect sizes, practice testing produced transfer relative to non-testing re-exposure (d = 0.40), but the benefit is greatest for application/inference questions and changed test formats, weakest for rearranged items and untested material, and bias-corrected estimates often show no positive transfer when favourable moderators are absent. [→ Pan & Rickard 2018](#pan-rickard-2018)

`q3 i?` In four experiments with prose passages, repeated testing produced better one-week performance than repeated restudying on new inferential questions, both within the same knowledge domain and across different domains. [→ Butler 2010](#butler-2010)

## Evidence

### Pan & Rickard 2018

Pan, S. C., & Rickard, T. C. (2018). Transfer of test-enhanced learning: Meta-analytic review and synthesis. *Psychological Bulletin, 144*(7), 710–756. [doi:10.1037/bul0000151](https://doi.org/10.1037/bul0000151)

`q4 · meta-analysis` · `i2 · medium effect, d=0.40` · `n=122 experiments (192 effect sizes, N=10,382)` · `quant-synthesis · r2`

A random-effects meta-analysis of 67 published and unpublished articles spanning more than 40 years, comparing practice testing with a non-testing re-exposure control on transfer tests. Testing yielded transferable learning overall (d = 0.40, 95% CI [0.31, 0.50]), strongest across test formats, to application and inference questions, and to medical-diagnosis problems, and weakest to rearranged stimulus-response items, to untested material seen during study, and to worked-example problems. Response congruency, elaborated retrieval practice and initial test performance strongly moderated transfer. Publication-bias corrections (PET-PEESE and selection methods) left moderator effects largely intact but substantially reduced the intercept, often indicating no positive transfer when none of those moderators is present — a significant qualification of the unconditional claim.

### Butler 2010

Butler, A. C. (2010). Repeated testing produces superior transfer of learning relative to repeated studying. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 36*(5), 1118–1133. [doi:10.1037/a0019902](https://doi.org/10.1037/a0019902)

`q3 · peer-reviewed experiment` · `i? · no effect size in the abstract read` · `n=4 experiments` · `causal · r?`

Participants studied prose passages and then either repeatedly restudied them or took repeated tests on them. A week later the final test used the same questions (Experiment 1a), new inferential questions from the same knowledge domain (Experiments 1b and 2), or new inferential questions from different knowledge domains (Experiment 3). Repeated testing produced better retention and transfer than repeated studying in every case, indicating the benefit is not limited to the specific response practised.

## Studies bearing on this claim

<!-- synthesis:start -->
*Does the benefit carry to new questions, inferences and applications, or only to the items practised?* This table gathers the studies behind this claim and the 18 narrower claims that bear on it: **12 distinct studies** (5 causal, 4 quant-synthesis, 3 review), `q2`–`q4`, 6 of 12 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Pan & Rickard 2018](https://doi.org/10.1037/bul0000151) | q4 · quant-synthesis · r2 | i2 · medium effect, d=0.40; i2; i? | this claim; [Practice testing yields transferrable learning relative to a nontesting reexposure control](testing-yields-transfer-versus-reexposure-control-d-040.md) (supports); [Transfer of test-enhanced learning is greatest across test formats, to application and inf](transfer-greatest-test-formats-application-inference-medical-mediator-cues.md) (supports); [Transfer of test-enhanced learning is weakest to rearranged stimulus-response items, to un](transfer-weakest-rearranged-untested-materials-worked-examples.md) (qualifies); [Response congruency, elaborated retrieval practice, and initial test performance strongly ](moderators-congruency-elaborated-retrieval-initial-test-performance.md) (qualifies) |
| [Butler 2010](https://doi.org/10.1037/a0019902) | q3 · causal · r? | i? | this claim |
| [Adesope 2017](https://doi.org/10.3102/0034654316689306) | q4 · quant-synthesis · r3 | i2 | [Practice tests benefit retention (g = 0.63) and transfer (g = 0.53) outcomes without a sig](practice-tests-aid-retention-and-transfer.md) (supports) |
| [Karpicke 2017](https://doi.org/10.1016/b978-0-12-809324-5.21055-9) | q2 · review · r3 | i?; i0 | [Retrieval practice enhances performance on final inference and transfer questions relative](retrieval-practice-improves-final-inference-and-transfer-questions.md) (supports); [Practicing retrieval of some portions of an educational text can enhance retention of rela](retrieval-induced-facilitation-of-nontested-text-material-requires-relational-encoding.md) (qualifies); [Retrieval practice effects on mediator-cued final tests have been positive, but Coppens et](mediator-cued-final-test-effects-of-retrieval-practice-may-be-small.md) (qualifies) |
| [Nero 2021](https://doi.org/10.24191/ajue.v17i4.16222) | q3 · causal · r2 | i? | [After retrieval practice, undergraduates score significantly higher on lower-order thinkin](retrieval-practice-lower-order-questions-outscore-higher-order-questions.md) (qualifies); [The effect of retrieval practice format on reading comprehension does not differ significa](retrieval-format-by-levels-of-thinking-interaction-not-significant.md) (qualifies) |
| [Donoghue & Hattie 2021](https://doi.org/10.3389/feduc.2021.581216) | q3 · quant-synthesis · r? | i1 · small effect on deep outcomes, d = 0.26 (0.60 surface); far transfer d = 0.39 | [Learning techniques have smaller average effects on deep than on surface outcomes, and som](learning-techniques-smaller-effects-on-deep-learning-and-far-transfer.md) (qualifies) |
| [Rohrer et al. 2010](https://doi.org/10.1037/a0017678) | q3 · causal · r2 | i2 | [In Experiment 1, retrieval practice enhanced children's performance on a transfer final te](testing-effect-transfer-final-test-experiment-1.md) (supports); [In Experiment 2, retrieval practice nearly doubled performance on a route-based transfer f](testing-effect-transfer-final-test-experiment-2.md) (supports) |
| [Brame CJ 2015](https://doi.org/10.1187/cbe.14-11-0208) | q2 · review · r2 | i? | [Testing improved transfer of knowledge to new domains relative to restudy (review-reported](testing-promotes-transfer-across-domains.md) (supports) |
| [Oxman 2024](https://doi.org/10.12688/f1000research.158087.1) | q3 · quant-synthesis · r2 | i? | [Practice tests are probably more effective than restudying for both retention of informati](practice-tests-probably-more-effective-than-restudying.md) (supports) |
| [Michelle L. Rivers 2025](https://doi.org/10.1007/s10648-025-10040-4) | q3 · causal · r2 | i? | [Retrieval practice transfers weakly across formats: practicing definitions gave no overt-o](transfer-across-term-definition-formats-mixed.md) (qualifies) |
| [van Gog 2015](https://doi.org/10.1007/s10648-015-9310-x) | q2 · review · r3 | i? | [Retrieval practice improved literal premise recall but did not improve deductive inference](retrieval-practice-premise-recall-not-inference-transfer.md) (counts against) |
| [Avvisati 2020](https://doi.org/10.1007/s10648-020-09520-6) | q3 · causal · r2 | i0 | [Mathematics test practice does not improve domain-general problem-solving ability](math-practice-no-effect-domain-general-problem-solving.md) (counts against) |
<!-- synthesis:end -->

## Discussion

**Scope of the claim.** The retrieval-practice literature distinguishes near transfer (applying knowledge to reworded or slightly varied problems) from far transfer (applying it to novel problem types or domains). The strongest documented benefits are for retention and near transfer; evidence for far transfer is thinner and more contested. Designers should treat "retrieval improves transfer" as most defensible when the transfer task shares structural features with the practiced material.

**Mechanism.** Retrieval is hypothesized to improve transfer because it forces learners to reconstruct knowledge and make it accessible under varied cues, rather than merely re-encountering it. Successful retrieval also consolidates memories and can reveal gaps that restudy conceals. This connects to [Spaced practice improves long-term retention](spaced-practice-improves-retention.md) — retrieval and spacing interact multiplicatively, with spaced retrieval producing the largest durable gains.

**Moderators and boundary conditions.** Retrieval practice benefits depend on successful retrieval: if learners fail to retrieve and receive no corrective feedback, the attempt can reinforce errors. Feedback after retrieval, and retrieval tasks that require some reconstruction (short answer, generation) rather than pure recognition, are generally associated with better outcomes — see [Feedback improves learning outcomes](feedback-improves-learning.md). As with [worked examples](../elements/demonstration.md), an expertise dimension likely applies — highly fluent learners may gain little from low-difficulty retrieval, consistent with the [expertise reversal effect](../theories/expertise-reversal-effect.md).

**Design implications.** To bias retrieval toward transfer rather than verbatim recall, vary the surface features of retrieval questions so learners must extract the underlying structure, and interleave retrieval across related topics rather than blocking by type. Pure recognition formats (multiple choice) are efficient for retention but provide weaker reconstruction demands than short-answer or generation formats. Successful retrieval also depends on material being within working-memory limits — see [Chunking reduces working memory load](chunking-reduces-working-memory-load.md).

**Open questions.** How retrieval practice supports transfer to genuinely novel problem structures, and how much task variability during retrieval is needed to produce flexible knowledge, remain active research questions. Two entries are recorded: a meta-analysis of 122 experiments (Pan & Rickard 2018, d = 0.40, but bias-corrected estimates often show no positive transfer when its favourable moderators are absent) and four laboratory experiments with prose passages (Butler 2010). Neither tests far transfer to new problem structures in classroom settings, so the claim is best read as conditional on those moderators. <!-- deprecated (2026-10-05, stale beside two recorded entries): Until evidence entries are added, the strength of this specific transfer claim should be treated as provisional. -->

## Related Claims

- [Spaced practice improves long-term retention](spaced-practice-improves-retention.md) — spacing and retrieval interact; spaced retrieval is the strongest durable-learning combination
- [Testing improves retention of learned material](retrieval-practice-improves-retention.md) — the core testing effect on retention, of which transfer is an extension
- [Feedback improves learning outcomes](feedback-improves-learning.md) — feedback after retrieval attempts is a key moderator of retrieval benefits
- [Desirable difficulties enhance learning](desirable-difficulties-enhance-learning.md) — retrieval practice is the canonical desirable difficulty
- [Chunking reduces working memory load](chunking-reduces-working-memory-load.md) — successful retrieval depends on material being within working-memory limits
- [The benefits of retrieval practice do not depend on an exact match between initial retrieval practice conditions and the final test format](retrieval-practice-benefits-do-not-require-matching-initial-and-final-test-formats.md) — related
- [Retrieval practice enhances performance on final inference and transfer questions relative to restudying, although a single-word fill-in-the-blank task did not](retrieval-practice-improves-final-inference-and-transfer-questions.md) — a narrower finding that bears on this claim
- [Students given retrieval practice instructions spontaneously used a repeated retrieval strategy on new materials one week later without further instructions](spontaneous-strategy-transfer-one-week-delay.md) — related
- [The authors attribute the spaced-practice knowledge benefit to deeper learning or transfer, because quiz and final-test items were never repeated](spaced-practice-benefit-reflects-transfer-not-item-memorization.md) — related
- [The review reports that simulation games support near transfer of knowledge but evidence for long-term or far transfer is less robust](simulation-near-transfer-robust-far-transfer-weak.md) — related
- [The classroom testing effect transfers to mismatched test formats, but consistent quiz–exam formats yield a significantly larger effect (g = 0.531 vs. g = 0.399).](format-consistency-moderates-classroom-testing-effect.md) — a narrower finding that bears on this claim
- [Effects of pre-instruction testing on untested but studied materials are highly inconsistent across experiments and materials](pretesting-untested-materials-inconsistent.md) — related
- [Testing benefits retention over a conservative restudy control, establishing the testing effect as robust](testing-effect-robust-versus-restudy-control.md) — related
- [Practice testing yields transferrable learning relative to a nontesting reexposure control condition (d = 0.40)](testing-yields-transfer-versus-reexposure-control-d-040.md) — possibly the same claim (merge candidate)
- [Transfer of test-enhanced learning is greatest across test formats, to application and inference questions, to medical diagnosis problems, and to mediator and related word cues](transfer-greatest-test-formats-application-inference-medical-mediator-cues.md) — possibly the same claim (merge candidate)
- [Transfer of test-enhanced learning is weakest to rearranged stimulus-response items, to untested materials seen during initial study, and to problems involving worked examples](transfer-weakest-rearranged-untested-materials-worked-examples.md) — possibly the same claim (merge candidate)
- [Testing effects are stronger when practice and final test formats are identical (g = 0.63) than dissimilar (g = 0.53), supporting transfer-appropriate processing](tap-identical-formats-stronger-effect.md) — related
- [Effects of implicit strategies (higher-order questioning, concept mapping, discussion) on CT are inconclusive, with domain-specific gains that fail to transfer](implicit-strategies-inconclusive-domain-specific-only.md) — related
- [Intervention types (cue-generation encoding-based, retrieval-based, cue-attention, cue-selection) do not substantially differ in effectiveness](intervention-types-no-substantial-difference.md) — related
- [Retrieval practice enhances learning across domains and the lifespan in applied educational settings](retrieval-practice-enhances-learning-applied-settings.md) — a broader claim this one bears on
- [Spacing content over time and interweaving different content strengthens learning and retention](spacing-interleaving-improve-retention.md) — related
- [A systematic review of 50 classroom experiments found retrieval practice yields medium-to-large benefits in most cases, but only 6% were conducted in non-WEIRD countries](retrieval-practice-review-50-classroom-experiments.md) — related
- [Response congruency, elaborated retrieval practice, and initial test performance strongly influence the likelihood of positive transfer](moderators-congruency-elaborated-retrieval-initial-test-performance.md) — related
- [Publication-bias assessments substantially reduce the intercept prediction, often indicating no positive transfer when the identified moderators are absent](publication-bias-reduces-intercept-no-transfer-without-moderators.md) — possibly the same claim (merge candidate)
- [Learning techniques have smaller average effects on deep than on surface outcomes, and somewhat smaller effects on far than on near transfer](learning-techniques-smaller-effects-on-deep-learning-and-far-transfer.md) — related
- [Retrieval practice effects on mediator-cued final tests have been positive, but Coppens et al. (2016) concluded the true effect may be only about 0.10 to 0.20](mediator-cued-final-test-effects-of-retrieval-practice-may-be-small.md) — related
- [Existing theoretical accounts attributing the testing effect to enhanced semantic elaboration receive limited support](limited-support-semantic-elaboration-testing-accounts.md) — related
- [Practice tests benefit retention (g = 0.63) and transfer (g = 0.53) outcomes without a significant difference between them](practice-tests-aid-retention-and-transfer.md) — related
- [Questioning Strategies Improve Learning](questioning-strategies-improve-learning.md) — related
- [One commentary argues that frequent testing pays off on later comprehensive tests of the same material, and that no course-wide intervention is known to raise grades in other courses](testing-effect-limited-to-comprehensive-tests.md) — related
- [Drawing benefits depend on knowledge type assessed, with recent meta-analytic evidence contradicting the higher-level-knowledge account](drawing-knowledge-type-dependence.md) — related
- [Higher-level quiz questions engage learners in generative activities as well as retrieval](higher-level-quiz-questions-engage-generative-activities.md) — related
- [Without initial instruction, repeated worked examples produce better generalization than repeated retrieval practice](repeated-worked-examples-beat-repeated-retrieval-without-instruction.md) — reports the opposite
- [When learners receive initial instruction, retrieval practice yields better generalization than worked examples regardless of item variability](retrieval-practice-beats-worked-examples-with-initial-instruction.md) — a narrower finding that bears on this claim
- [Studying with the material available during post-testing yielded higher post-test and delayed retention scores but worse transfer than retention-based studying](material-availability-studying-tradeoffs.md) — related
- [Retrieval practice boosts learning, and the testing effect generalizes to the acquisition of entirely new material (forward testing effect)](testing-effect-backward-and-forward.md) — related
- [Post-testing yields significantly better retention than pre-testing with the same quiz questions, even though the pre-testing group spent longer in training (position effect)](quiz-position-post-beats-pre-latimier.md) — a narrower finding that bears on this claim
- [Spaced practice, elaboration, and dual coding are reported more frequently by students with excellent academic performance, while interleaving, retrieval practice, and concrete examples show no significant differences](spaced-practice-elaboration-dual-coding-differ-by-performance.md) — related
- [No interaction between practice and final test question format: matching formats does not enhance the retrieval effect, challenging transfer-appropriate processing](no-format-interaction-challenges-tap.md) — related
- [Research-supported study techniques (high elaboration, retrieval practice, focusing) correlate positively with secondary school grades, while spacing and low elaboration do not](supported-techniques-correlate-grades-secondary.md) — related
- [The authors hypothesise that the long-menu format encourages retrieval practice that may support mid- and long-term retention](long-menu-encourages-retrieval-practice-hypothesis.md) — related
- [Retrieval practice produced greater meaningful learning than elaborative concept mapping, including on inference and concept-map final tests (review-reported)](retrieval-practice-beats-concept-mapping.md) — related
- [Testing improved transfer of knowledge to new domains relative to restudy (review-reported)](testing-promotes-transfer-across-domains.md) — a narrower finding that bears on this claim
- [Learning from failed quiz attempts appears highly specific to problem format and generally lacks transfer to a new problem context](failed-attempt-learning-lacks-transfer.md) — a narrower finding that bears on this claim
- [Students with self-identified prior exposure to presentation topics outperform those with none on retention and transfer quiz questions](prior-exposure-predicts-presentation-quiz-performance.md) — related
- [Quiz-based feedback methods showed a consistent but non-significant trend of stronger performance on novel post-learning tasks involving new concept combinations](quiz-feedback-trend-novel-task-transfer.md) — a narrower finding that bears on this claim
- [Practising retrieval in any question format enhances 1-week retention on both verbatim and inference questions relative to a no-retrieval study-only control](retrieval-practice-all-formats-enhance-retention.md) — related
- [Final-assessment performance was higher on verbatim questions than on inference questions across experiments](verbatim-outperform-inference-questions.md) — a narrower finding that bears on this claim
- [In Experiment 1, retrieval practice enhanced children's performance on a transfer final test more than study alone (26% vs. 11%)](testing-effect-transfer-final-test-experiment-1.md) — a narrower finding that bears on this claim
- [Repeated testing produces better transfer of learning than repeated studying, including far transfer to new knowledge domains](retrieval-practice-enhances-transfer-butler.md) — a narrower finding that bears on this claim
- [Studying prior related material as prose yields no transfer advantage over studying it as a summary](transfer-no-prose-advantage-related-material.md) — related
- [The testing effect across different final test types runs contrary to a transfer-appropriate-processing account](testing-effect-contrary-to-tap-view.md) — related
- [Testing effects with educational materials reflect processes beyond reexposure, since testing often beats additional study of the same target material](testing-effect-exceeds-restudy.md) — related