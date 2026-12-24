---
type: element
id: constructed-response-assessment-items
title: Constructed-Response Assessment Items
description: Completion, short-answer, and extended-response (essay) items ask students to recall and produce an answer rather than recognize one, reducing guessing but introducing a genuine scoring-reliability problem that model answers, sample-reading, and rubrics are all meant to address.
canonical: true
status: review
generated:
  by: claude/unspecified
  at: 2026-08-29
---

# Constructed-Response Assessment Items

> **Element** · [All elements](index.md)
> **Evidence** · 99 claims (26 for, 71 mixed, 2 against) · 73 studies (25 design, 15 causal, 14 associational, 12 review, 4 quant-synthesis, 2 theoretical, 1 qualitative), `q1`–`q4` · 8 of 73 report an effect size · 99 claims rest on one study

## Description
Constructed-response items ask students to recall information and produce their own answer rather than recognize a provided one, which reduces guessing compared with [selected-response items](selected-response-assessment-items.md). Two major kinds are used: **completion/short-answer** items (answerable in a word, phrase, number, or symbol — the same underlying format whether phrased as a statement to complete or a question to answer) and **extended-response** items (answers ranging from a paragraph to several pages, often called essay questions when they run long).

Completion and short-answer items are easy to construct and are sometimes called "objective" on the assumption that only one answer is correct — but unless a question is phrased very precisely, multiple genuinely correct answers often exist ("Where was President Lincoln born?" can correctly be answered "in a log cabin," "on Sinking Spring Farm," "in Hardin County," or "in Kentucky"), which undercuts that objectivity in practice. Common errors: more than one defensibly correct answer; too many blanks in one item, making it confusing rather than difficult in the intended way; and blank-length or spacing that inadvertently cues the expected answer.

Extended-response items are the most adaptable format for measuring complex learning outcomes — particularly integration and application — and, because they require writing, double as a way to assess writing skill directly. They have a reputation for being easy to write, but a genuinely well-constructed item (one clearly worded, tied to the actual learning outcome, and capable of assessing complex thinking) is hard to devise. Common errors: an ambiguous question that gives students no real guidance on what's being asked (leaving them free to answer "yes" or "no," or to address only one of several plausible dimensions of the topic); scoring without a rubric, so the same teacher scores the same response differently depending on unrelated factors (unexpected responses, irrelevant information, grammatical errors); a "halo" effect from grading one student's whole test at once rather than one question across all students at once, so accumulated impressions of a given student bleed into how later answers on the same paper are scored; and offering students a choice of prompts, which undermines score comparability since students are no longer really taking the same test.

The central disadvantage of extended-response items is unreliable scoring: different teachers can score an identical response differently, and the same teacher can score the same response differently on different occasions (Linn & Miller, 2005). Several concrete steps improve scoring reliability and validity: (1) write an outline of a model answer before scoring begins, to make explicit what students are actually expected to include; (2) read a sample of student answers first, to calibrate expectations and notice common misconceptions before scoring in earnest; (3) decide in advance how irrelevant information and mechanical errors (grammar, spelling) will be handled, rather than deciding ad hoc per paper; and (4) score using either point-scoring or a scoring rubric, rather than an unstructured overall impression. In **point-scoring**, specific components of an answer are each assigned a point value — useful for consistency, but prone to pulling attention toward easily-counted facts (e.g., naming risk factors) at the expense of the higher-level thinking the item may actually have been designed to assess. A **scoring rubric** that describes the quality of an answer at each performance level is generally the stronger alternative when higher-order thinking is the real target — see [Rubrics](../strategies/rubrics.md).

## Design Implications

### Context
#### Requirements
- A genuinely clear prompt: well-constructed extended-response items make the actual task explicit through wording and, often, planning notes or hints, not through length or elaborateness alone
- A model answer and a scoring plan (rubric or point-scoring) prepared before scoring begins, not improvised paper by paper
#### Constraints
- Completion and short-answer items outside mathematics are poorly suited to complex learning outcomes and are frequently harder to score reliably than they first appear, since genuinely unambiguous phrasing is difficult to achieve
- Extended-response scoring reliability degrades specifically when there is no rubric, when papers are graded question-by-question-per-student rather than one question across all students, and when choice among prompts is offered
- Point-scoring's ease of use comes at a real cost to validity when the actual goal is higher-order thinking rather than fact enumeration

### Target Learners
- All students in a K-12 or classroom-assessment context; extended-response items are the natural choice when the learning goal itself requires integration, application, or written expression that selected-response items structurally cannot assess

### Target Learning Goals
- Recall and production of specific factual content (completion/short-answer); integration, application, and writing skill (extended-response)

### Affordances
- [Rubrics](../strategies/rubrics.md) — the recommended scoring structure for extended-response items when higher-order thinking, not just factual coverage, is the target
- [Validity, Reliability, and Bias in Classroom Assessment](../principles/validity-reliability-and-bias-in-classroom-assessment.md) — the scoring-reliability problem this page describes is a direct instance of that principle's reliability concerns

### Claims
<!-- Claims bearing on this element, each a link to a claim page followed by its evidence tag, e.g. [+M] -->
- [Adding writing prompts and essays to state English language arts assessments shifted classroom instruction toward writing](../claims/ela-writing-prompts-shift-instruction.md) [~W]
- [Despite generally accurate feedback, the LLM's scoring explanations could be unpredictable and prone to logical inconsistency, failing to award points even when citing the correct rubric directive](../claims/llm-logical-inconsistency-scoring-feedback.md) [-W]
- [LLMs overrate short underdeveloped essays and over-penalize minor language errors in well-developed essays](../claims/llm-overrate-short-essays-overpenalize-errors.md) [~W]
- [Adding a model answer to the GPT-4 prompt was counterproductive, lowering scoring reliability](../claims/model-answer-in-prompt-lowered-reliability.md) [~W]
- [Different LLMs rely on different subsets of rubric traits when assigning essay scores](../claims/llms-weight-rubric-traits-differently.md) [~W]
- [For short-answer questions, real student responses received higher LLM-likelihood estimates than LLM-generated responses, a reversal of the pattern in other tasks](../claims/short-answer-detection-reversal.md) [~W]
- [Students perceive AI scoring as accurate for grammar, mechanics, and organization but skeptical of its ability to evaluate diverse styles, complex writing, tone, and emotion](../claims/ai-scoring-perceptions-lower-vs-higher-order.md) [~W]
- [Admissions staff rate essays they perceive as AI-generated lower than essays they believe are human-written, even after adjusting for measured essay quality and actual AI authorship](../claims/perceived-ai-use-lowers-staff-quality-ratings.md) [-W]
- [The revised Round II grading workflow reduced AI over-awarding and total-score MAD, most clearly for OE1 (7.1% to 4.8%) and QM (9.4% to 3.8%)](../claims/revised-workflow-reduces-overawarding-mad.md) [~W]
- [Claude3 and PaLM2 show substantial agreement but fall short on identifying failing grades](../claims/claude3-palm2-substantial-agreement-failing-grades.md) [~W]
- [Newer LLM generations such as GPT-4 generally outperform GPT-3.5 in short-answer grading accuracy, but this advantage is not consistent across all tasks and domains](../claims/gpt4-advantage-uneven-across-tasks.md) [+W]
- [Prompt quality and detailed scoring rubrics significantly influence the accuracy and consistency of LLM-generated grades](../claims/prompt-rubric-quality-drives-llm-grading.md) [~W]
- [AI-assigned total scores on a handwritten chemistry exam align strongly with TA-assigned totals (R2 = 0.91), while per-problem agreement is lower (R2 = 0.61–0.85)](../claims/ai-total-scores-align-with-ta-grades-chemistry-exam.md) [+W]
- [The 1988 GED essay was to be scored holistically on a six-point scale by two independent readers, with a third when their scores differed by more than one point](../claims/ged-essay-holistic-six-point-two-readers.md) [+W]
- [Human inter-rater reliability with a single rubric exceeded the ±5-point equivalence margin used for rubric-source comparisons](../claims/human-inter-rater-disagreement-exceeds-margin.md) [+W]
- [A page-by-page, rubric-guided multimodal LLM workflow graded an authentic handwritten exam in about three hours at roughly $100 in token costs, versus about $3,500 in TA time](../claims/ai-grading-workflow-feasibility-cost.md) [~W]
- [Adapting the scoring mechanism substantially reduced ceiling effects found in the pilot study](../claims/skt-srl-scoring-reduced-ceiling-effects.md) [~W]
- [In one German secondary-school chemistry test, multiple-choice single-select items were less difficult than open-ended items, and delayed perceived task difficulty ratings related more strongly to relative item difficulty for open-ended items](../claims/answer-format-availability-affects-difficulty-and-ratings.md) [+W]
- [Automated essay scoring can achieve high agreement with human raters but faces calibration constraints](../claims/aes-high-agreement-calibration-constraint.md) [~W]
- [Transformer-based NLP models achieve automated essay scoring with correlations to human grading exceeding 0.85](../claims/bert-essay-scoring-correlation-085.md) [+W]
- [AEEGS and human raters produced nearly equivalent, low mean scores (5.94 vs 5.97 of 20), with AEEGS slightly higher](../claims/aeegs-human-mean-scores-equivalent-low.md) [~W]
- [Six closed-model configurations grade at or below the human inter-grader floor of 2.61/35 on the CV exam, with the best reaching MAE 1.64](../claims/closed-llm-graders-below-human-floor.md) [+W]
- [A construction-focused correctness rubric underperformed behavior-focused and undefined prompts for LLM scoring of code explanations](../claims/construction-rubric-underperformed-llm-scoring.md) [+W]
- [Sentence embedding models reach only moderate agreement and need human supervision for open-ended grading](../claims/embedding-models-moderate-agreement-need-supervision.md) [+W]
- [Equivalence failures under human evaluators were confined to five assignment-by-question-type cells, four of them on code questions](../claims/five-cells-exceeded-equivalence-margin.md) [~W]
- [Human scoring and feedback for HDR takes about 11 minutes 30 seconds per learner, while GPT-based scoring and feedback is nearly instant](../claims/hdr-human-scoring-time-burden.md) [+W]
- [Hint-based prompts raise ChatGPT scoring agreement with human experts to 98–100%, while no-hint prompts are unstable (Q2 precision 0.42)](../claims/hint-prompts-raise-llm-scoring-agreement.md) [+W]
- [Human evaluators' prioritization of essential features was significantly better for low-quality essays than for average- and high-scoring essays](../claims/human-prioritization-varies-by-essay-quality.md) [~W]
- [In one study of five LLMs scoring 60 undergraduate essays on IELTS rubric dimensions, systematic underestimation of human scores was the dominant bias trend, with some models also compressing scores into a narrow range](../claims/llm-essay-scoring-systematic-underestimation.md) [~W]
- [LLM agreement with human examiners is limited in fast mode and improves in thinking mode for three of four models tested](../claims/llm-fast-mode-limited-thinking-mode-better-agreement.md) [~W]
- [A short strict-grader preamble knocks 14 of 17 open-weights LLM graders out of the graded band on a computer-vision exam, with three stopping grading outright](../claims/llm-grader-strict-persona-collapse.md) [~M]
- [Machine–machine agreement exceeds human–machine agreement but remains below human–human agreement](../claims/machine-machine-above-human-machine-below-human-human.md) [~W]
- [A multi-armed bandit controller achieves scoring accuracy comparable to exhaustive grid search while reducing LLM calls by 78.4% and token consumption by 72.8%](../claims/mab-prompt-selection-reduces-aes-costs.md) [~W]
- [NLP-based feedback generation for textual student answers in large courses reduced grading effort by up to 85% with high precision (reported from Bernius et al.)](../claims/nlp-feedback-reduced-grading-effort-85-percent.md) [~W]
- [Native speaking fourth graders answered more open-ended text comprehension questions correctly than non-native speakers (Study 2)](../claims/native-speakers-outperform-text-comprehension.md) [~W]
- [Benchmarking shows NLP-based automated essay scoring achieves grading times up to 80% faster than human graders while maintaining comparable accuracy](../claims/nlp-grading-80-percent-faster-benchmark.md) [~W]
- [Ensembles of operational raters outperform the LLMs: two raters suffice on average across aspects, but larger ensembles are needed for individual aspects](../claims/rater-ensembles-outperform-llms-feedback.md) [~W]
- [Rubric-enhanced prompting (Variant 2) raises LLM assigned scores relative to the no-rubric baseline, with model-specific gaps at particular taxonomy levels](../claims/rubric-prompting-raises-llm-assigned-scores.md) [~W]
- [On assessment item Q10, describing a TinkerPlots plot, 32% of students achieved the maximum score of 4 and 70% achieved half marks or better](../claims/q10-plot-description-scores.md) [~W]
- [Removing detailed rubric explanations from prompts improved grading accuracy across all approaches in an ablation study](../claims/simplified-prompts-outperform-detailed-rubrics.md) [~W]
- [Word count correlates with suggested final grade, with the ordering Gemini Pro > humans > ChatGPT > Gemini among statistically significant correlations (human Spearman's rho = 0.603)](../claims/wordcount-grade-correlation-llm-human.md) [~W]
- [Open response format is associated with higher Alpha than multiple choice in knowledge tests](../claims/knowledge-test-alpha-response-format.md) [+W]
- [Grading variability: 40.7% of grade variance lies between teachers and essay quality is the largest random effect](../claims/variance-decomposition-teacher-grading.md) [+W]
- [Experiential attitudes toward feedback predict agreement with expert criteria on weak-essay grades](../claims/feedback-attitudes-predict-expert-consensus.md) [~W]
- [Scores based on only two compositions were too unreliable to measure pupils' writing ability, with about 17 compositions estimated as needed for a reliability of 0.85](../claims/composition-reliability-requires-many-samples.md) [+W]
- [Text reading relates more strongly to multiple-choice, cloze, and oral open-ended comprehension tasks than to written open-ended and retell tasks](../claims/comprehension-task-type-moderates-text-reading-relation.md) [~W]
- [The scale reduces spread on individual compositions without reducing the spread of median scores across compositions (range of medians 32 points in both conditions)](../claims/hillegas-scale-preserves-median-spread.md) [~W]
- [Random Forest performed slightly better overall than SVM and Complement Naive Bayes for classifying short exam answers, with an average F-score of 0.82](../claims/random-forest-slightly-better-for-answer-classification.md) [~W]
- [Rubric-aligned NLP features for evidence and organization outperform proxy-feature and coherence baselines and generalize across datasets](../claims/rubric-aligned-nlp-features-outperform-proxies.md) [+W]
- [LLM grading performance is markedly worse for open-ended history and philosophy questions than for content-based astronomy and astrobiology questions](../claims/llm-grading-worse-on-open-ended-questions.md) [~W]
- [Building c-rater scoring models with an automatically generated lexicon gave kappa comparable to manually built models in 11 of 12 scenarios](../claims/c-rater-automated-concept-scoring-comparable-kappa.md) [+W]
- [SVM with RoBERTa sentence embeddings was the most accurate automatic scoring method (κ = .82) among the four tested combinations](../claims/roberta-svm-most-accurate-scoring-pisa.md) [~W]
- [Wise-crowd content models for summary assessment correlate well with an educational rubric, manually and via two automated NLP methods](../claims/wise-crowd-content-model-summary-assessment.md) [+W]
- [Klein '11 LSA approach achieved its desired effectiveness only after manually marking the majority of student answers, totaling 83 percent across scenarios](../claims/klein-lsa-manual-marking-83-percent.md) [~W]
- [GPT-4o frequently makes characteristic errors in homework assessment, including failing to recognize unit and numeric equivalences, marking complete solutions incomplete, and mishandling alternative methods and notations](../claims/gpt4o-characteristic-assessment-error-types.md) [~W]
- [Autograding is most accurate for numeric answers, and error rates vary less than 8% across languages](../claims/numeric-answers-most-accurate-language-variation-under-8.md) [~W]
- [MSE loss performed at least as well as cross-entropy loss for pseudo-regression scoring of constructed response items](../claims/mse-loss-at-least-as-effective-as-cross-entropy.md) [+W]
- [Finetuned DeBERTa-v3-large models achieved human-like agreement on nine of ten NAEP math constructed response items in the held-out test set](../claims/deberta-human-like-agreement-nine-of-ten-naep-math-items.md) [~W]
- [Inter-rater reliability between human experts and AI coding is very low](../claims/low-irr-experts-vs-ai-coding.md) [~W]
- [LLMs cannot effectively perform in-context learning for short answer scoring, but cross-prompt pre-finetuning substantially boosts their zero-shot performance](../claims/llm-icl-insufficient-prefinetuning-boosts-zero-shot.md) [~W]
- [Cross-prompt finetuning of a pre-finetuned 8B LLM on 50 instances per prompt achieves average QWK of 0.85, comparable to professional human graders (0.87)](../claims/cross-prompt-finetuning-8b-human-level.md) [~W]
- [Fine-tuning several pre-trained LLMs with class balancing, data augmentation, and tailored input modification reaches near human-level automated scoring accuracy on most extended-response mathematics assessment items](../claims/fine-tuned-llms-near-human-math-scoring.md) [~W]
- [Feature-based short-answer scoring systems may be less susceptible to certain student gaming attempts than end-to-end neural models](../claims/feature-based-asas-less-gaming-susceptible.md) [~W]
- [Two human raters of the ASAP D7 essays agreed at 0.60 QWK on average across four rubrics, from 0.54 for Style to 0.69 for Ideas](../claims/d7-human-rater-agreement-qwk-060.md) [+W]
- [The introduction reports that deep learning and NLP techniques predicted fine-grained rubric scores of student essays with success well beyond the agreement level between two human raters](../claims/deep-learning-essay-scoring-beyond-human-rater-agreement.md) [~W]
- [Holistic scoring of German university students' essays posed significant challenges to both a neural model and an SVM with n-gram features](../claims/german-essay-scoring-challenges-both-models.md) [~W]
- [The proposed AES system predicts holistic essay scores through predicted rubric scores, achieving a QWK of 0.78, competitive with cutting-edge AES tools reporting 0.77–0.81](../claims/aes-holistic-qwk-078-competitive.md) [+W]
- [LLMs can grade short-answer reading comprehension questions with accuracy comparable to human experts, supporting formative assessment grading](../claims/llm-grading-reading-comprehension-expert-comparable.md) [+W]
- [Among six tested MLP architectures, classifiers achieved higher exact-match accuracy on rubric scores, while regression and ensemble variants achieved higher QWK on some rubrics](../claims/aes-architecture-comparison-d7.md) [~W]
- [No correlation between evenness of response score distribution and ML model performance](../claims/no-correlation-evenness-ml-performance.md) [~W]
- [An automated scoring engine matched experienced human markers yet was rejected over the confidentiality-explainability conflict](../claims/crase-scoring-equivalent-to-human-markers-rejected.md) [~W]
- [Expert graders show high agreement among themselves when scoring a written exam on first degree equations](../claims/expert-inter-rater-agreement-high-written-exam.md) [+W]
- [LLM-generated essay scores correlated moderately to strongly with expert human assessor scores](../claims/llm-essay-scoring-correlates-with-experts.md) [~W]
- [Global rating scales by expert practitioners are as reliable as item-specific checklists and less labour intensive to devise](../claims/global-rating-scales-as-reliable-as-checklists.md) [~W]
- [The parabola achievement test used was a 27-item open-ended instrument with high internal consistency (Cronbach's alpha 0.942) and near-perfect inter-rater agreement](../claims/pat-27-item-reliable-achievement-test.md) [+W]
- [The Writing Pal automated writing evaluation achieves expert-equivalent accuracy, with 44-55% exact and 94-96% adjacent accuracy](../claims/writing-pal-awe-expert-equivalent-accuracy.md) [+W]
- [Concordance between LLM and human ratings is generally, not uniformly, higher for binary rubric components than for ternary components](../claims/higher-concordance-binary-than-ternary-components.md) [~W]
- [Mistral 7B shows high ICCs but low Fleiss kappa when scoring summary statements](../claims/mistral-7b-high-icc-low-fleiss-kappa.md) [~W]
- [The AI tended to award slightly generous scores and occasionally under-emphasised mechanistic reasoning](../claims/ai-tends-generous-scores-underemphasises-mechanistic-reasoning.md) [~W]
- [The text features that best predicted human essay scores differed between two exams for learners of English, so one exam's scoring features may not suit another](../claims/aes-predictive-features-not-generalizable-across-corpora.md) [~W]
- [How well human raters agreed on a short-answer item showed no reliable association with how well language models scored it, while reading items were scored less accurately than science items](../claims/human-difficulty-does-not-predict-llm-difficulty.md) [~W]
- [Large language models agreed with human coders most on whether students' essays listed a theory concept and least on whether they defined it correctly](../claims/coding-dimension-listing-easier-than-correct-defining.md) [~W]
- [An automated scoring model's scores correlated .64 with human scores on 97 unseen English exam essays, below the .75 of an earlier model that included coherence features](../claims/fce-regression-comparable-to-prior-aes-work.md) [~W]
- [An automated scoring model using 114 language features put 73% of TOEFL essays in the same low, medium or high level as human raters, against 33% by chance](../claims/broad-linguistic-features-73-percent-toefl11-classification.md) [+W]
- [Language models coded student essays with fewest errors for a theory with 6 concise concepts and most errors for one with 13 overlapping concepts](../claims/theory-complexity-affects-llm-coding-agreement.md) [~W]
- [On one physics explanation task, eleven AI scoring approaches matched the expert score 67% to 78% of the time; trained classifiers erred more often by scoring too high, and two GPT models by scoring too low](../claims/ml-overestimates-llm-underestimates-pattern.md) [~W]
- [The accuracy of language models at scoring short answers varied from item to item, and the pattern differed across studies and training approaches](../claims/item-implementation-instability-scoring.md) [~W]
- [Repeat AI scoring of the same transcripts is stable for history taking and total score but less stable for communication](../claims/ai-scoring-repeat-stability-communication-weaker.md) [~W]
- [The five markers were inconsistent in their grading, with ICC values near zero and a significant ANOVA](../claims/marker-grading-inconsistency-icc-near-zero.md) [~W]
- [In automated evaluation, equivalence with the human baseline depended on the evaluator model: DeepSeek V3 met equivalence for all rubric sources while GPT-4.1 and GPT-4o scored below the baseline](../claims/llm-evaluator-equivalence-depends-on-model.md) [~W]
- [Written short answer items correlate more strongly with CE scores than other OE formats, though OE type does not moderate the mean score difference](../claims/written-short-answer-stronger-oe-ce-correlation.md) [~W]
- [True scores underlying expert ratings and automated scores are highly related, with estimated true-score correlations near 1.0](../claims/clauser-1999-true-score-correlations-near-1-across-scoring-methods.md) [~W]
- [Inter-rater reliability of expert rubric scoring was excellent for AP Physics 1 (all ICC > 0.90) and generally strong but more variable for AP Physics 2](../claims/expert-rubric-scoring-reliability-icc.md) [~W]
- [LLM prediction and generation performance is reliable for essay scoring, short-answer grading, and content generation](../claims/llm-prediction-generation-performance-reliable.md) [~W]
- [Error distributions differed directionally across LLMs: Claude produced more false positives (14.2%), whereas Gemini and ChatGPT produced more false negatives (25.9% and 47.9%, respectively)](../claims/llm-ospe-asymmetric-error-patterns.md) [~W]
- [In the pilot, there was no difference in scores between open-ended and multiple-choice versions of the test](../claims/pilot-open-ended-mcq-no-difference.md) [~W]

## The evidence by question
- *Which practice format: short answer, multiple choice, or matching the final test?* [Evidence on whether initial short-answer questions produce more learning than initial multiple-choice questions is mixed, with recent studies finding little or no difference](../claims/short-answer-versus-multiple-choice-retrieval-practice-evidence-is-mixed.md) [~M]
- *Do markers scoring the same responses agree, and do written criteria bring their judgements closer?* [Raters differed significantly in severity/leniency in the MFRM analysis](../claims/raters-differed-severity-mfrm.md) [+M]
- *Can a language model score learners' written constructed responses as a trained human marker would, and on which tasks?* [In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11](../claims/llm-grading-mixed-against-human-raters.md) [~M]

## Related Elements

- [Selected-Response Assessment Items](selected-response-assessment-items.md) — the complementary item family for recognition-level goals
- [Computer-delivered figural response test items for architecture](figural-response-items-architecture.md)

## Examples

- A third-grade mathematics extended-response item asking students to divide books among classrooms and explain their reasoning in words (Illinois Standards Achievement Test, 2006)
- A fifth-grade science item asking students to plan a full investigation (prediction, materials, controlled/manipulated variables, procedure) rather than just answer a single question (Washington State Assessment of Student Learning, 2004)
- [Give learners control over how learning is measured via assessment choices and science-fair-type projects](../strategies/learner-controlled-assessment-science-fair-projects.md)
- [Assess game-based learning outcomes using pre/post knowledge tests and satisfaction surveys](../strategies/pre-post-tests-and-satisfaction-surveys-for-game-based-learning.md)
- [Use open-ended self-assessment with graded recall to drive content prioritization](../strategies/open-ended-self-assessment-drives-prioritization.md)
- [Use automated assessment across MCQs, short free-text answers, and essay marking to increase feedback during learning](../strategies/automated-assessment-three-approaches-strategy.md)
- [Use appropriately prompted LLMs to assess students' written explanations at scale in large-enrollment courses](../strategies/llm-written-explanation-assessment-at-scale-strategy.md)
- [Use multiple prompts across several writing types in accountability writing assessments](../strategies/strategy-multiple-prompts-writing-types-accountability.md)

## Key Sources
- Linn, R. L., & Miller, M. D. (2005). *Measurement and assessment in teaching* (9th ed.). Pearson.
- Arduini-Van Hoose, N. (2020). Teacher-made assessments. In *Educational psychology*. Retrieved from https://edpsych.pressbooks.sunycreate.cloud. CC BY-NC-SA 4.0.
