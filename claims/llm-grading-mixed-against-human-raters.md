---
type: claim
title: "In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11"
description: "In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11"
id: llm-grading-mixed-against-human-raters
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-12
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
recheck_by: 2029
sources:
  - id: marcin-jukiewicz-and-michał-wyrwa-2026
    resource: "https://doi.org/10.3390/app16020680"
    title: "Marcin Jukiewicz and Michał Wyrwa. (2026). Can ChatGPT Replace the Teacher in Assessment? A Review of Research on the Use of Large Language Models in Grading and Providing Feedback. Appl. Sci. 2026, 16, 680. https://doi.org/10.3390/app16020680"
    author: Marcin Jukiewicz and Michał Wyrwa
    q: 3
    i: "?"
    kind: review
    rigour: 3
---

# In a review of 42 studies, generative AI graded comparably to humans in 12 comparisons and worse in 11

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · review `r3` · `q3`
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q3 i?` Across the reviewed studies, GenAI performed worse than humans in 11 cases and comparably in 12 cases for grading quality. [→ Marcin Jukiewicz and Michał Wyrwa 2026](#marcin-jukiewicz-and-micha-wyrwa-2026)
`q3 i?` For shorter, more straightforward tasks GenAI performance tends to be similar to human graders, while longer, complex, or subjective assignments reveal a lack of nuance. [→ Marcin Jukiewicz and Michał Wyrwa 2026](#marcin-jukiewicz-and-micha-wyrwa-2026)

## Evidence

### Marcin Jukiewicz and Michał Wyrwa 2026

Marcin Jukiewicz and Michał Wyrwa. (2026). Can ChatGPT Replace the Teacher in Assessment? A Review of Research on the Use of Large Language Models in Grading and Providing Feedback. Appl. Sci. 2026, 16, 680. https://doi.org/10.3390/app16020680

`q3 · i?` · `review · r3`

The review's synthesis of 42 empirical studies reports the tally of grading comparisons: "GenAI performed worse than humans in 11 cases" and was comparable in 12. No pooled effect size is printed, so no magnitude is reported.

> "The analyzed studies yield mixed results when comparing GenAI and human assessment. GenAI performed worse than humans in 11 cases. In 12 instances, its effectiveness was comparable to human ratings."

## Studies bearing on this claim

<!-- synthesis:start -->
*Can a language model score learners' written constructed responses as a trained human marker would, and on which tasks?* This table gathers the studies behind this claim and the 26 narrower claims that bear on it: **22 distinct studies** (8 design, 7 associational, 3 review, 2 causal, 1 qualitative, 1 quant-synthesis), `q1`–`q3`, 0 of 22 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Marcin Jukiewicz and Michał Wyrwa 2026](https://doi.org/10.3390/app16020680) | q2 / q3 · review · r3 | i? | this claim; [Prompt quality and detailed scoring rubrics significantly influence the accuracy and consi](prompt-rubric-quality-drives-llm-grading.md) (qualifies); [Newer LLM generations such as GPT-4 generally outperform GPT-3.5 in short-answer grading a](gpt4-advantage-uneven-across-tasks.md) (qualifies) |
| [Jerin George Mathew 2026](https://doi.org/10.48550/arxiv.2603.23714) | q2 · associational · r2 | i? | [Out-of-the-box LLMs agree with human essay grades far less than human raters agree with ea](llm-essay-scoring-weak-human-agreement.md) (supports); [LLMs overrate short underdeveloped essays and over-penalize minor language errors in well-](llm-overrate-short-essays-overpenalize-errors.md) (supports); [Different LLMs rely on different subsets of rubric traits when assigning essay scores](llms-weight-rubric-traits-differently.md) (supports) |
| Jukiewicz 2025 | q2 · associational · r2 | i? | [Even the best LLM reaches only moderate agreement with human teacher grades (claude-haiku-](moderate-human-ai-grading-agreement.md) (supports) |
| [Habibullah 2026](https://doi.org/10.48550/arxiv.2609.29333) | q2 · causal · r2 | i? | [Six closed-model configurations grade at or below the human inter-grader floor of 2.61/35 ](closed-llm-graders-below-human-floor.md) (qualifies) |
| [Pecuchova 2025](https://doi.org/10.1007/s40593-025-00517-2) | q2 · design · r2 | i? | [Claude3 and PaLM2 show substantial agreement but fall short on identifying failing grades](claude3-palm2-substantial-agreement-failing-grades.md) (qualifies) |
| [Jan Cvengros and Gerd Kortemeyer 2026](https://doi.org/10.1007/s44163-026-01606-4) | q2 · design · r2 | i? | [AI-assigned total scores on a handwritten chemistry exam align strongly with TA-assigned t](ai-total-scores-align-with-ta-grades-chemistry-exam.md) (qualifies) |
| [Olvet DM 2026](https://doi.org/10.1007/s40670-026-02638-2) | q2 / q3 · design · r3 | i? | [Most faculty–GPT-4 scoring discrepancies were only one-point differences, shrinking across](oeq-scoring-discrepancies-mostly-one-point.md) (qualifies); [Adding a model answer to the GPT-4 prompt was counterproductive, lowering scoring reliabil](model-answer-in-prompt-lowered-reliability.md) (qualifies) |
| [Praveen Pathak 2026](https://doi.org/10.48550/arxiv.2608.20521) | q2 · design · r3 | i? | [The revised Round II grading workflow reduced AI over-awarding and total-score MAD, most c](revised-workflow-reduces-overawarding-mad.md) (qualifies) |
| [Cohn 2025](https://doi.org/10.48550/arxiv.2504.02323) | q1 · qualitative · r1 | i? | [Despite generally accurate feedback, the LLM's scoring explanations could be unpredictable](llm-logical-inconsistency-scoring-feedback.md) (supports) |
| [Markus S. Feser & Paul L. Tschisgale 2026](https://doi.org/10.48550/arxiv.2607.28210) | q2 · associational · r2 | i? | [Lower linguistic quality of physics explanations went with higher odds that AI-based scori](ai-scoring-underestimates-linguistically-weak-physics-explanations.md) (supports) |
| [Long DY 2026](https://doi.org/10.3389/feduc.2025.1648661) | q2 · review · r2 | i? | [In one reviewed study, GPT-4 automated essay scoring showed score inflation, with AI–human](gpt4-essay-score-inflation.md) (supports) |
| [floden](https://doi.org/10.51388/20.500.12265/293) | q2 · associational · r? | i? | [ChatGPT's exam scores were within 10% of human grades 70% of the time in a study of AI-bas](chatgpt-grading-within-10-percent-human.md) (qualifies) |
| [Wuan Shuen Yap 2025](https://doi.org/10.3352/jeehp.2025.22.20) | q2 · design · r2 | i? | [GPT-4 makes score calculation errors when grading exam answers, most often on a dosage cal](gpt-4-score-calculation-errors-highest-on-dosage-item.md) (qualifies) |
| [Reza Farzi 2026](https://doi.org/10.18192/olbij.v15i1.7773) | q2 · associational · r1 | i? | [ChatGPT-3.5 feedback on EAP argumentative essays aligns closely with human instructor scor](chatgpt-feedback-aligns-with-human-scoring-but-weak-on-rhetorical-structure.md) (supports) |
| Michael Hardy 2026 | q2 · quant-synthesis · r2 | i? | [Meaning-dependent (reading) short-answer items reliably lower LLM agreement with human rat](meaning-dependence-lowers-llm-scoring-agreement.md) (supports) |
| [Gao Xiaoxing 2026](https://doi.org/10.2196/95578) | q3 · associational · r2 | i? | [LLM-generated total scores showed moderate agreement with faculty ratings of VSP history-t](llm-vsp-scoring-moderate-agreement-faculty.md) (supports) |
| [Akhund 2026](https://doi.org/10.1080/10872981.2026.2684837) | q3 · associational · r2 | i? | [LLM-generated scores on multimodal OSPE items correlate strongly with human scores in rank](llm-ospe-rank-agreement-paradox.md) (supports) |
| [Marcos Abreu 2026](https://doi.org/10.1088/1361-6552/ae8110) | q2 · design · r2 | i? | [AI-generated scores show weak agreement with instructor grading of physics lab reports (ρ ](ai-batch-grading-weak-agreement-instructor-scores.md) (qualifies) |
| [Curi 2026](https://doi.org/10.48550/arxiv.2609.05143) | q2 · design · r2 | i? | [LLM-based scoring of Spanish argumentative writing achieves 60–80% per-item accuracy, slig](llm-scoring-spanish-writing-60-80-accuracy-below-human-agreement.md) (supports) |
| [Zhang Wenjia (Stella) 2026](https://doi.org/10.2196/92826) | q2 · review · r3 | i? | [Agreement between AI-generated competency scores and human ratings was mixed across studie](ai-ssp-score-agreement-with-human-ratings-mixed.md) (supports) |
| [Zhongzhou Chen and Tong Wan 2024](https://doi.org/10.1119/perc.2024.pr.chen) | q2 · design · r2 | i? | [Scaffolded COT prompting brings GPT-3.5 grading agreement with human raters to 70%-80%, co](scaffolded-cot-human-level-agreement-gpt35-grading.md) (qualifies) |
| [Funayama 2025](https://doi.org/10.1007/s40593-025-00474-w) | q2 · causal · r2 | i? | [Cross-prompt finetuning of a pre-finetuned 8B LLM on 50 instances per prompt achieves aver](cross-prompt-finetuning-8b-human-level.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [ChatGPT's exam scores were within 10% of human grades 70% of the time in a study of AI-based grading](chatgpt-grading-within-10-percent-human.md) — related
- [LLM-generated feedback is more comprehensive in volume than human feedback but is sometimes too generic, abstract, or misaligned with the assigned grade](llm-feedback-volume-vs-quality.md) — a narrower finding that bears on this claim
- [A short strict-grader preamble knocks 14 of 17 open-weights LLM graders out of the graded band on a computer-vision exam, with three stopping grading outright](llm-grader-strict-persona-collapse.md) — related
- [Purpose-built chatbot effects on educational performance are mixed, with some studies showing no benefits or worse outcomes than comparison conditions](educational-performance-mixed-ai-chatbots.md) — a broader claim this one bears on
- [LLMs perform worse on complex, open-ended, or subjective assignments than on short, clearly formulated answers](llm-struggle-open-ended-subjective-tasks.md) — related
- [AI scoring shows a systematic conservative bias, under-grading writing so 15.3% (2024) and 16.5% (2025) of human-passing tests would fail under AI scoring](ai-scoring-systematic-under-grading-bias-pass-fail.md) — related
- [Course Context Raised an LLM Grader's Agreement on Terse Answers and Lowered It on Long Ones](course-context-helps-sparse-items-and-dilutes-rich-ones.md) — related
- [In one study of five LLMs scoring 60 undergraduate essays on IELTS rubric dimensions, systematic underestimation of human scores was the dominant bias trend, with some models also compressing scores into a narrow range](llm-essay-scoring-systematic-underestimation.md) — related
- [Higher-scoring students tend to be more reliable graders (except the very best), and students are least biased when grading peers with similar scores](grader-grade-relates-to-grading-reliability.md) — related
- [In a self-referential framework, LLMs, particularly GPT-4.1, tend to outperform a single operational human rater at identifying relative weaknesses (negative feedback) across several Language and Content aspects](llms-outperform-single-rater-negative-feedback.md) — related
- [Newer LLM generations such as GPT-4 generally outperform GPT-3.5 in short-answer grading accuracy, but this advantage is not consistent across all tasks and domains](gpt4-advantage-uneven-across-tasks.md) — related
- [ChatGPT-3.5 feedback on EAP argumentative essays aligns closely with human instructor scoring and identifies surface-level issues, but is less effective on rhetorical structure and contextual nuance](chatgpt-feedback-aligns-with-human-scoring-but-weak-on-rhetorical-structure.md) — a narrower finding that bears on this claim
- [LLM Short-Answer Graders Agree With One Human Rater More, and the Other Less, Than the Two Raters Agree With Each Other](llm-short-answer-graders-can-reach-human-rater-agreement.md) — related
- [Sentence embedding models reach only moderate agreement and need human supervision for open-ended grading](embedding-models-moderate-agreement-need-supervision.md) — a narrower finding that bears on this claim
- [Newer LLM generations do not consistently agree better with human essay graders](no-consistent-generational-improvement-llm-grading.md) — related
- [LLMs overrate short underdeveloped essays and over-penalize minor language errors in well-developed essays](llm-overrate-short-essays-overpenalize-errors.md) — related
- [Claude3 and PaLM2 show substantial agreement but fall short on identifying failing grades](claude3-palm2-substantial-agreement-failing-grades.md) — related
- [Even the best LLM grader reaches only moderate agreement with human teachers, below the threshold for good reliability](moderate-human-ai-grading-agreement.md) — related
- [Pooling Repeated LLM Grades Does Not Improve Agreement on Short Answers](pooling-repeated-llm-grades-does-not-improve-agreement.md) — a narrower finding that bears on this claim
- [ChatGPT 3.5 grading with the best prompt was significantly lower than official IELTS examiner grades, indicating systematic bias in absolute grading](llm-grades-significantly-lower-than-examiners.md) — a narrower finding that bears on this claim
- [LLMs show discoverability bias: they accurately identify only high-quality open-ended biology responses and miss nuanced misconceptions](llm-discoverability-bias-open-ended-biology-assessment.md) — a narrower finding that bears on this claim
- [LLM grading performance is markedly worse for open-ended history and philosophy questions than for content-based astronomy and astrobiology questions](llm-grading-worse-on-open-ended-questions.md) — related
- [LLMs can grade short-answer reading comprehension questions with accuracy comparable to human experts, supporting formative assessment grading](llm-grading-reading-comprehension-expert-comparable.md) — related
- [Agreement between AI-generated competency scores and human ratings was mixed across studies, with some reporting moderate to strong agreement and others showing score inflation and inconsistent performance](ai-ssp-score-agreement-with-human-ratings-mixed.md) — a narrower finding that bears on this claim
- [Meaning-dependent (reading) short-answer items reliably lower LLM agreement with human raters compared with more fact-based science items](meaning-dependence-lowers-llm-scoring-agreement.md) — related
- [Three LLMs showed inconsistent systematic bias on multimodal OSPE grading: Claude over-scored by +2.5 points (proportional), Gemini under-scored by −5.0 and ChatGPT by −10.0 points (non-proportional)](llm-ospe-systematic-bias-bland-altman.md) — related
- [AI assistance enabled grading of 88% of 3,080 short-answer answers across 271 students in four courses](ai-assisted-grading-scale-3080-saq-answers.md) — related
- [AI-assisted grading does not significantly differ from human grading in short-answer score discrimination in the pooled sample](ai-grading-pooled-discrimination-null.md) — related
- [LLM-generated feedback quality ratings are similar to human ratings, whereas LLM authenticity ratings are higher and presumably inaccurate](llm-zero-shot-rater-feedback-similar-authenticity-inflated.md) — related
- [AI-generated short-form physics essays marked by five independent markers averaged 71 ± 2%, in strong agreement with the module average of 71 ± 5%](ai-essays-first-class-physics-essay-marks.md) — related
- [LLM marking agrees with human markers on only about half of graded Physics answers, and assigns higher, less variable normalized scores than humans](llm-marking-concordance-with-humans-about-half.md) — a narrower finding that bears on this claim
- [AI grades more leniently than teaching assistants and clusters rubric item grades more strongly, indicating holistic rather than differentiated grading](ai-grades-leniently-and-holistically.md) — a narrower finding that bears on this claim
- [GPT-4-based grading of open answers aligns moderately with expert human graders, with an average grade difference of 2.75%](gpt4-grading-aligns-with-human-graders.md) — a narrower finding that bears on this claim
- [Scaffolded COT prompting brings GPT-3.5 grading agreement with human raters to 70%-80%, comparable to agreement between two human raters](scaffolded-cot-human-level-agreement-gpt35-grading.md) — related
- [Blind LLM grading of undergraduate physics solutions is substantially more lenient than human grading, driven by mathematical hallucinations](llm-blind-grading-lenient-hallucinations.md) — related
- [Frontier open-source LLMs translated complex typed student physics responses at about 88% accuracy, 8.5% below the 96.5% human-grader agreement threshold](llm-equation-extraction-88-percent-below-human-threshold.md) — related
- [Model-expert agreement on question diversity is very weak, with the model systematically overestimating diversity relative to experts](genai-question-diversity-weak-agreement.md) — related
- [The LLM was less likely than the human grader to mark a student as completely correct](llm-less-likely-to-mark-completely-correct.md) — a narrower finding that bears on this claim
- [Authorship effects do not inflate AI-marking validity estimates; if any bias operates it runs in the conservative direction](authorship-bias-conservative-direction.md) — related
- [An LLM grader using a four-level explanation-quality rubric achieved substantial agreement with human consensus scores (quadratic-weighted κ=0.78).](llm-grader-substantial-agreement-human-consensus.md) — a narrower finding that bears on this claim
- [Three AI chatbots scored 80.0% of available marks when answering grade-12 IT exam questions](ai-chatbots-80-percent-exam-marks.md) — related
- [Averaging two or three GPT-4 grading attempts slightly raises overall agreement with human graders, but not consistently across score bands](averaging-gpt-4-grading-attempts-slightly-raises-agreement.md) — related
- [GPT-4 agreement with human graders on pharmacy exam answers ranges from moderate to excellent depending on the item type](gpt-4-grading-agreement-varies-by-exam-item-type.md) — a narrower finding that bears on this claim
- [GPT-4 makes score calculation errors when grading exam answers, most often on a dosage calculation item with many half-mark steps](gpt-4-score-calculation-errors-highest-on-dosage-item.md) — a narrower finding that bears on this claim
- [Four general-purpose LLMs all scored below a top human candidate on two Italian notary-exam drafting tasks and missed mandatory requirements in blind marking](all-llms-fail-notary-exam-goal-directed-planning.md) — a narrower finding that bears on this claim
