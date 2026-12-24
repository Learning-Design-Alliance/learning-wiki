---
type: element
id: selected-response-assessment-items
title: Selected-Response Assessment Items
description: Multiple-choice, true-false, and matching items ask students to select rather than construct a response — easy to score objectively, but hard to write well, and appropriate mainly for recognition-level rather than complex learning goals.
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-08-29
---

# Selected-Response Assessment Items

> **Element** · [All elements](index.md)
> **Evidence** · 64 claims (11 for, 47 mixed, 6 against) · 48 studies (20 causal, 11 associational, 6 design, 5 review, 3 quant-synthesis, 2 qualitative, 1 theoretical), `q1`–`q3` · 11 of 48 report an effect size · 61 claims rest on one study

## Description
In selected-response items — multiple-choice, true-false, and matching — students select a response the teacher or test developer provides rather than constructing one in their own words, so the item measures recognition rather than recall. Because results don't depend on a scorer's judgment (and so are often machine-scored), these items are called "objective," and their elimination of scoring error increases reliability. But teachers who rely on objective items exclusively risk reducing the validity of their overall assessment, since objective items aren't appropriate for every learning goal — effective assessment depends on aligning the technique to the actual goal (if the goal is for students to conduct an experiment, they should be asked to conduct one, not asked about conducting one).

**True-false items** suit factual knowledge — vocabulary, formulae, dates, proper names, technical terms. They're efficient (simple structure, quick to complete) and easier to construct than multiple-choice or matching items, but carry a 50 percent guessing probability, which makes it hard to interpret how much a given score actually reflects knowledge. **Matching items** present two parallel columns (terms, phrases, symbols, or numbers) for the student to pair up, typically with more items in the second column than the first (so a single error doesn't force a second one); they mostly measure lower-level knowledge — people and achievements, dates and events, terms and definitions — and depend on genuinely homogeneous columns, which are harder to construct than they look. **Multiple-choice items** are the most widely used selected-response format because, unlike true-false and matching, they can be adapted to assess higher-order thinking (application) as well as factual recall; students must recognize the correct answer rather than merely reject the incorrect one, and four or five alternatives reduce guessing well below the true-false item's 50 percent.

Common item-writing errors, by format:

| Format | Error | Why it fails |
|---|---|---|
| True-false | Broad generalization stated as absolutely true or false | A statement that's "usually" true (e.g., "The president is elected to office") ignores real exceptions (succession), making the item ambiguous |
| True-false | Opinion presented as fact | A statement some people believe and others don't has no defensible true-false answer |
| True-false | Two ideas combined in one item | If one half is true and the other false, students can't tell which to mark |
| True-false / multiple-choice | Irrelevant cues | Absolute qualifiers ("always," "never," "all") tend to signal false items; qualified language ("usually," "generally") tends to signal true ones — students learn to exploit the pattern rather than the content |
| Matching | Non-homogeneous columns | Mixing categories (e.g., a mix of dates and names) in one column lets students eliminate options by category rather than by knowing the answer |
| Matching | More than ~10 items per list | Long lists (recommended range: 4-7) make the search itself the difficulty, not the content |
| Matching | Non-logical order | An alphabetized or otherwise unordered second column forces time-consuming searching unrelated to the content being tested |
| Multiple-choice | Unclear stem | A stem that doesn't clearly state the problem (e.g., a list of true/false facts about a country followed by "which statement is true") forces students to evaluate every alternative as its own true-false item |
| Multiple-choice | Implausible distractors | An alternative anyone could rule out on background knowledge alone effectively turns a four-option item into a much easier two- or three-option one |
| Multiple-choice | Irrelevant cues | A correct alternative that's noticeably longer, or grammatically mismatched incorrect alternatives, or an uneven distribution of the correct answer across positions, all let test-savvy students guess without knowing the content |
| Multiple-choice | "All of the above" | Lets a student who confirms the first two alternatives as true skip evaluating the rest, and lets one confirmed-false alternative rule out the option entirely — neither behavior tests the intended knowledge |

Other common item-writing mistakes cut across formats: unclear wording (leaving students unsure what's actually being asked), lifting sentences directly from the textbook or lecture notes (removing them from their original context can quietly change or obscure their meaning), and testing trivial facts (the exact year of a theorist's birth) rather than what's actually important to know.

## Design Implications

### Context
#### Requirements
- Careful, deliberate item construction — selected-response items are easy to *score* but hard to *write* well, and most common problems stem from teachers not investing enough time in construction
- A learning goal genuinely suited to recognition-level assessment, since aligning item type to the actual instructional goal is what makes the assessment valid in the first place
#### Constraints
- True-false items carry a 50 percent guessing floor that limits how confidently a score can be interpreted
- Selected-response formats as a whole are poorly suited to complex learning outcomes like integration, application-in-context, or written expression — see [Constructed-Response Assessment Items](constructed-response-assessment-items.md) for formats built for those goals
- Deliberately including some negative-phrased items to give students practice with a format standardized tests use is a defensible tradeoff, but should be a deliberate choice, not an accident

### Target Learners
- All students in a K-12 or classroom-assessment context; true-false's guessing floor makes it a weaker choice specifically when a precise estimate of individual knowledge matters

### Target Learning Goals
- Recognition-level factual, definitional, and lower-order conceptual knowledge (true-false, matching); recognition-level knowledge extending to application (multiple-choice)

### Affordances
- [Validity, Reliability, and Bias in Classroom Assessment](../principles/validity-reliability-and-bias-in-classroom-assessment.md) — selected-response items trade some validity (format constrains what can be assessed) for reliability (no scorer judgment involved)

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Taking initial multiple-choice tests without feedback can lead students to later produce the incorrect lure answers they selected, even when an overall retrieval practice benefit occurs](../claims/multiple-choice-lures-can-be-learned-as-false-knowledge.md) [-W]
- [Initial short-answer tests outperform initial multiple-choice tests mainly when feedback follows them; without feedback, the higher initial success of multiple-choice tests can favor multiple-choice](../claims/feedback-determines-whether-short-answer-retrieval-outperforms-multiple-choice.md) [~W]
- [Having more multiple-choice alternatives benefits later retention when initial retrieval success is high but hurts learning when it is low](../claims/effect-of-more-multiple-choice-alternatives-depends-on-initial-retrieval-success.md) [~W]
- [Evidence on whether initial short-answer questions produce more learning than initial multiple-choice questions is mixed, with recent studies finding little or no difference](../claims/short-answer-versus-multiple-choice-retrieval-practice-evidence-is-mixed.md) [~W]
- [MCQs generated by the generate-then-validate SLM pipeline are generally answerable and unambiguous, as judged by seven human experts](../claims/slm-generated-mcqs-answerable-unambiguous-human-judges.md) [+W] — attached 2026-10-11 from Generate-Then-Validate: Question Generation for Education, which proposed "Generate-Then-Validate: a Phi-2-based question generation pipeline with expansive generation and selective validation".
- [Candidate selection is a second bottleneck: an oracle ranker over proposed candidates substantially raises proportional match, and plausibility checks reject some valid distractors](../claims/candidate-selection-loss-oracle-ranker.md) [~W]
- [The multiple-choice component of the revised ELA placement test strongly measured overall ELA performance, but few items strongly measured the three specific ELA domains](../claims/cmi-ela-test-strong-overall-weak-domain-measurement.md) [~W]
- [Teachers' dyslexia knowledge differs depending on whether an item presents a term or an explanation of the term](../claims/dyslexia-knowledge-term-versus-explanation-items.md) [~W]
- [LLM-written quiz questions were practical to use in data science lectures but mostly too easy to tell students apart, with about 70% of items answered correctly by everyone](../claims/llm-generated-retrieval-practice-deployable-but-high-accuracy-limits-variance.md) [~W]
- [Lesson designers report LLM-generated lessons save substantial time drafting scenarios and multiple-choice questions](../claims/llm-lessons-time-saving-scenario-drafting.md) [~W]
- [Distractor distribution did not differ across ChatGPT, Google Gemini and NLE MCQs](../claims/distractor-distribution-does-not-differ-across-sources.md) [~W]
- [Judging learning-objective alignment of generated MCQs is more subjective than answering them, with only moderate human agreement](../claims/lo-alignment-judgment-more-subjective-than-answering.md) [~M]
- [MCQ accuracy was high (above 87%) across all conditions with no significant difference between diverse and generic explanations](../claims/mcq-accuracy-no-significant-condition-difference.md) [~W]
- [Children are considerably more overconfident about incorrect answers to true-false questions than about incorrect answers to open-ended questions](../claims/overconfidence-incorrect-answers-higher-true-false.md) [-W]
- [In one German secondary-school chemistry test, multiple-choice single-select items were less difficult than open-ended items, and delayed perceived task difficulty ratings related more strongly to relative item difficulty for open-ended items](../claims/answer-format-availability-affects-difficulty-and-ratings.md) [+W]
- [AI pilots found models not yet capable of high-quality math output generation, including multiple choice problems, coherent word problems, and math visuals](../claims/ai-not-capable-math-output-generation.md) [~W]
- [Model and student error patterns on IVDA MCQs show limited question-level consistency but comparable difficulty distributions for easiest and hardest questions](../claims/limited-model-student-question-level-alignment.md) [~W]
- [Multiple-choice testing increases the later production of multiple-choice lures as answers on cued recall tests, even under warning against guessing](../claims/mc-testing-increases-lure-production.md) [-W]
- [PeerWise student ratings of multiple-choice questions correlate well with instructor ratings (0.5 and 0.58)](../claims/peerwise-student-ratings-correlate-instructor-ratings.md) [~W]
- [The true-versus-false statement accuracy difference is larger for misconception than control trials, and significant for science but not maths](../claims/trial-statement-interaction-science-not-maths.md) [~W]
- [Competitive true-false questions can produce benefits similar to competitive multiple-choice questions for previously asked and related questions](../claims/competitive-true-false-similar-benefits.md) [~W]
- [Open response format is associated with higher Alpha than multiple choice in knowledge tests](../claims/knowledge-test-alpha-response-format.md) [-W]
- [Word-picture matching task accuracy was predicted by post-test scores but not pre-test scores, supporting it as a concurrent measure of learning](../claims/matching-task-post-scores-concurrent-learning.md) [~W]
- [Case-based (vignette) MCQs are classified as testing higher-order thinking and discriminate better between low- and high-information students](../claims/case-based-questions-higher-order-value.md) [~W]
- [Expert evaluation found the hybrid system's generated MCQ stems promising in usefulness and grammatical correctness](../claims/expert-evaluation-mcq-stems-promising.md) [~W]
- [Most LLM-generated MCQs from video transcripts met established quality criteria, with 84.05% rated clear, 86.38% containing plausible distractors, and 93.39% directly answerable](../claims/llm-mcq-video-quality-ratings-majority-clear.md) [+M] — attached 2026-10-29 from Giacomo Cassano et al. (2026), which proposed "LLM-based framework generating MCQs from video transcripts with the IWF checklist embedded in the generation prompt".
- [Implausible distractors were associated with low perceived difficulty: 80% of questions with implausible distractors were rated Easy](../claims/implausible-distractors-easy-difficulty-association.md) [~W]
- [The authors interpret LLM-based MCQ generation as better suited to declarative, explicitly stated knowledge than to context-dependent, procedural, or inferential knowledge](../claims/llm-mcg-declarative-knowledge-clearer-items.md) [+W]
- [The most frequent formal flaw was an unfocused stem (IWF 13, 31.13% of items), usually from indefinite-article wording, though instructors judged such items still usable](../claims/iwf13-unfocused-stem-indefinite-article.md) [~W]
- [121 of the 242 correct MCQs (47.08% of all 257 generated) met all evaluated criteria and only four items exhibited three or more flaws](../claims/mcq-flaw-cooccurrence-121-pass-all.md) [+W]
- [No significant difference in item discrimination index or point biserial correlation between ChatGPT 3.5 and human-generated MCQs](../claims/chatgpt-35-human-item-discrimination-no-difference.md) [~W]
- [Multiple-choice question scores may not fully represent medical students' overall performance](../claims/mcq-scores-limited-assessment-scope.md) [-W]
- [Blind expert assessment of GPT-4-generated MCQs found the majority valid as exam questions, with problematic-question rates varying by field](../claims/gpt4-blind-assessment-majority-valid.md) [~W]
- [In the one human-versus-LLM comparison a review found, human-written MCQs scored higher overall than ChatGPT-generated ones (30 versus 20 of 50), while the AI was far faster](../claims/humans-outperform-chatgpt-mcq-quality.md) [~W]
- [Most reviewed studies (5 of 8) demonstrated that LLMs can produce MCQs valid for medical exams](../claims/llm-mcq-generation-majority-valid.md) [+W]
- [Chat-GPT generated more valid physiology MCQs than Bard and Bing, but at a lower difficulty level](../claims/chatgpt-more-valid-lower-difficulty-than-bard-bing.md) [~W]
- [A post-search study found no significant difference in item difficulty between AI- and human-generated MCQs, but higher discriminatory power for human questions](../claims/laupichler-difficulty-equal-discrimination-human-higher.md) [~W]
- [Practicing French vocabulary by writing or typing leads to higher spelling scores than practicing by multiple choice](../claims/writing-typing-beat-multiple-choice-spelling.md) [-W]
- [In one nonrandomised study, a BOPPPS-based blended class outscored a lecture class on single-choice examination questions but not significantly on true/false or case-based essay questions](../claims/boppps-advantage-single-choice-only.md) [~W]
- [GPA and gender effects on performance vary by question format](../claims/gpa-gender-effects-vary-by-format.md) [~W]
- [Discrimination factor does not differ significantly among EMQ, MCQ, and SAQ formats](../claims/discrimination-factor-no-format-difference.md) [~W]
- [The facial nerve anatomy knowledge test showed high reliability with KR20 of 0.96 after pilot removal of two questions](../claims/facial-nerve-test-kr20-reliability.md) [~W]
- [GenAI-assisted items had more distractor-functioning red flags — nonfunctioning and negatively discriminating distractors — although these differences were not statistically significant](../claims/genai-mcq-distractor-red-flags.md) [~W]
- [Student-generated MCQs showed higher item discrimination than AI-generated MCQs, with a small effect size and a majority of AI items in the poor-discrimination band](../claims/student-gen-items-higher-discrimination.md) [+W]
- [Distractor efficiency did not differ significantly between AI-generated and student-generated exams](../claims/distractor-efficiency-no-difference.md) [~W]
- [Human-edited GenAI-assisted items achieved plausible difficulty: mean difficulty index did not differ significantly and more GenAI-assisted items fell in the acceptable difficulty range](../claims/genai-mcq-plausible-difficulty.md) [+W]
- [ChatGPT generated usable MCQs roughly five times faster than educator panels but with a 44% rejection rate](../claims/chatgpt-mcq-generation-speed-rejection-tradeoff.md) [~W]
- [ChatGPT-generated and educator-generated MCQs show no statistically significant difference in difficulty index in a real dental exam](../claims/chatgpt-educator-mcq-no-difficulty-difference.md) [~W]
- [Long-menu and Type A question formats have equivalent discriminatory power when applied to identical question stems in summative exams](../claims/long-menu-type-a-equivalent-discriminatory-power.md) [~W] — attached 2026-11-09 from Cerutti Bernard et al. (2019), which proposed "Long-menu question format for computer-based assessment".
- [Long-menu questions are more difficult than Type A questions on identical stems, with an average success rate 6.34 percentage points lower](../claims/long-menu-more-difficult-than-type-a.md) [~M] — attached 2026-11-09 from Cerutti Bernard et al. (2019), which proposed "Long-menu question format for computer-based assessment".
- [Long-menu questions were easier than Type A questions and showed no significant difficulty difference versus Pick N questions](../claims/long-menu-easier-than-type-a.md) [~W] — attached 2026-11-09 from Cerutti B et al. (2016), which proposed "Long-menu question format for computer-based assessment".
- [Wording the answer choices as “amount of unbalanced charge” rather than “net charge” is associated with a larger fraction of introductory physics students recognizing that charges of opposite sign but equal absolute value correspond to equal amounts](../claims/unbalanced-charge-wording-increases-equal-amount-recognition.md) [+W] — attached 2026-11-18 from Alexis Olsho et al. (2020), which proposed "Charged Spheres two-version multiple-response assessment item probing interpretation of negative signs in charge".
- [Students underprepared in math who finished chemistry with required weekly support sessions scored higher than college-ready students on open-ended final exam questions, with no reliable difference on multiple-choice questions](../claims/final-exam-open-ended-underprepared-significantly-higher.md) [~W]
- [Five-option MCQs contain substantially more non-functioning distractors than three-option MCQs](../claims/five-option-mcq-more-non-functioning-distractors.md) [~W]
- [ChatGPT-generated and educator-generated MCQs show no statistically significant difference in discriminative index in a real dental exam](../claims/chatgpt-educator-mcq-no-discrimination-difference.md) [~W]
- [Case-based MCQ maintain discriminative power across academic levels while factual questions discriminate less in high scorers](../claims/case-based-mcq-maintain-discrimination.md) [~W]
- [Faculty members cannot reliably assign a cognitive level to multiple-choice items, agreeing with consensus ratings on only 57% of items (κ = 0.33)](../claims/low-agreement-cognitive-level-classification.md) [~W]
- [Faculty members' predictions of multiple-choice item difficulty are only weakly correlated with actual student scores, with correct difficulty estimates on 48% of items](../claims/faculty-item-difficulty-prediction-weak.md) [+W]
- [Reducing MCQs from five to three options slightly raises item difficulty index without a statistically significant difference](../claims/three-option-mcq-difficulty-index-slightly-higher.md) [~W]
- [Reducing MCQ distractors from three to two does not compromise item difficulty, discriminative power, or overall quality in second-year medical exams](../claims/two-vs-three-distractors-no-psychometric-difference.md) [~W]
- [Bloom's taxonomy cognitive level of multiple-choice items shows no significant relationship to actual item difficulty or item discrimination](../claims/cognitive-level-no-relation-difficulty.md) [~W]
- [Item difficulty was slightly higher (easier) for 3-option items on the ITE-CCM only, while item discrimination was similar between formats on both exams](../claims/three-option-item-difficulty-discrimination-similar.md) [~W]
- [Factual MCQs are significantly more likely to be easy than clinical case-based MCQs, and absence of low-functioning distractors is inversely associated with item ease](../claims/factual-questions-easier-lfd-absence-inverse-ease.md) [~W]

## The evidence by question
- *Which practice format: short answer, multiple choice, or matching the final test?* [Evidence on whether initial short-answer questions produce more learning than initial multiple-choice questions is mixed, with recent studies finding little or no difference](../claims/short-answer-versus-multiple-choice-retrieval-practice-evidence-is-mixed.md) [~M]
- *Can taking a multiple-choice test teach learners the wrong answers it shows them, and does feedback prevent that?* [Taking initial multiple-choice tests without feedback can lead students to later produce the incorrect lure answers they selected, even when an overall retrieval practice benefit occurs](../claims/multiple-choice-lures-can-be-learned-as-false-knowledge.md) [~M]
- *Can selected-response items measure higher-order skills and specific domains, or mainly overall recognition-level knowledge?* Multiple-choice state tests are prone to ceiling and floor effects and do not measure higher-order skills well [+M]
- *Can a language model write usable multiple-choice items and distractors, or do its drafts need human review?* [AI-generated assessment items frequently need faculty correction, supporting AI as a draft generator within quality assurance](../claims/genai-assessment-items-draft-generator-quality-assurance.md) [+M]

## Related Elements

- [Constructed-Response Assessment Items](constructed-response-assessment-items.md) — the complementary item family for goals selected-response can't reach
- [Developmental checklists for one-to-one correspondence, classification, and seriation as teacher assessment and curriculum-planning tools](preschool-math-development-checklists.md)
- [Traditional multiple-choice test item structure: stem, alternatives, and plausible distractors](traditional-mc-item-stem-alternatives-distractors.md)
- [Sound unit test outcome measure for the TEEMSS evaluation](../products/teemss-sound-unit-test.md)

## Examples

- A true-false item testing whether "the U.S. Civil War Battle of Fort Sumter" occurred before or after a listed date, versus a poorly-worded version bundling two separate historical claims into one statement
- A multiple-choice item testing application of the "law of diminishing returns" concept via a novel scenario, versus one merely testing recall of the definition
- [Sequence retrieval practice from less effortful item types (multiple choice, factual) to more effortful ones (short answer, applied) as learners reach mastery](../strategies/sequence-practice-easy-to-difficult-item-types.md)
- [Use true-false examinations with immediate self-correction and public display of scores as a time-saving teaching and assessment routine](../strategies/true-false-immediate-correction-display-strategy.md)
- [Design multiple-choice self-training questions with at least six answers, distractor groups based on common mistakes, and negative points for wrong answers](../strategies/sst-question-design-six-answers-negative-points.md)
- [Use the knowledge matrix to classify and select assessment techniques by type and quality of knowledge measured](../strategies/matrix-classify-assessment-techniques.md)

## Key Sources
- Linn, R. L., & Miller, M. D. (2005). *Measurement and assessment in teaching* (9th ed.). Pearson.
- Arduini-Van Hoose, N. (2020). Teacher-made assessments. In *Educational psychology*. Retrieved from https://edpsych.pressbooks.sunycreate.cloud. CC BY-NC-SA 4.0.
