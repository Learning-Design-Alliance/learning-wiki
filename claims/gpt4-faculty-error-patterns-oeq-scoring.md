---
type: claim
title: GPT-4 scoring errors clustered on multiple possible answers, unrecognized vocabulary, and missed incorrect or missing answers, while faculty were overly generous graders
description: GPT-4 scoring errors clustered on multiple possible answers, unrecognized vocabulary, and missed incorrect or missing answers, while faculty were overly generous graders
id: gpt4-faculty-error-patterns-oeq-scoring
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: olvet-dm-2026
    resource: "https://doi.org/10.1007/s40670-026-02638-2"
    title: "Olvet DM, Kruidering M, Fulton TB, Truong B, Endo K, Lucito R, Willey JM. (2026). Can Generative Artificial Intelligence Reliably Score Open-Ended Question Assessments in Undergraduate Medical Education? Medical Science Educator 36:1539–1552. https://doi.org/10.1007/s40670-026-02638-2"
    author: Olvet DM, Kruidering M, Fulton TB, Truong B, Endo K, Lucito R, Willey JM
    q: 3
    i: "?"
    kind: design
    rigour: 3
  - id: olvet-dm-2026-2
    resource: "https://doi.org/10.1007/s40670-026-02638-2"
    title: "Olvet DM, Kruidering M, Fulton TB, Truong B, Endo K, Lucito R, Willey JM. (2026). Can Generative Artificial Intelligence Reliably Score Open-Ended Question Assessments in Undergraduate Medical Education? Medical Science Educator 36:1539–1552. https://doi.org/10.1007/s40670-026-02638-2"
    author: Olvet DM, Kruidering M, Fulton TB, Truong B, Endo K, Lucito R, Willey JM
    q: 3
    i: "?"
    kind: design
    rigour: 3
---

# GPT-4 scoring errors clustered on multiple possible answers, unrecognized vocabulary, and missed incorrect or missing answers, while faculty were overly generous graders

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r3` · `q3`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` GPT-4 could not score accurately when students provided multiple possibilities, missed incorrect transmission probabilities, and failed to recognize accurate vocabulary absent from the rubric. [→ Olvet DM 2026](#olvet-dm-2026)
`q3 i?` Faculty errors included awarding credit for true but non-responsive answers and missing minor errors or incorrect answers. [→ Olvet DM 2026 (2)](#olvet-dm-2026-2)

## Evidence

### Olvet DM 2026

Olvet DM, Kruidering M, Fulton TB, Truong B, Endo K, Lucito R, Willey JM. (2026). Can Generative Artificial Intelligence Reliably Score Open-Ended Question Assessments in Undergraduate Medical Education? Medical Science Educator 36:1539–1552. https://doi.org/10.1007/s40670-026-02638-2

`q3 · i?` · `design · r3`

Error pattern analysis from the Results, in which at least two faculty reviewed responses scored differently by faculty and GPT-4, using GPT-4's generated feedback to identify reasons for discrepancies on question 1A.

> "GPT-4 was unable to score accurately when students provided multiple possibilities. Also, GPT-4 often didn’t recognize when a student provided the incorrect transmission probability for Stephen’s sister or Alex."

### Olvet DM 2026 (2)

Olvet DM, Kruidering M, Fulton TB, Truong B, Endo K, Lucito R, Willey JM. (2026). Can Generative Artificial Intelligence Reliably Score Open-Ended Question Assessments in Undergraduate Medical Education? Medical Science Educator 36:1539–1552. https://doi.org/10.1007/s40670-026-02638-2

`q3 · i?` · `design · r3`

Findings of the faculty error review in the Results section. The article also reports faculty missed minor errors and sometimes gave full credit when students provided only one of two critical answers on question 2A.

> "We found that faculty were overly generous graders and awarded credit for responses that were true but did not answer the question. Students sometimes used confusing language, which also made it difficult for faculty to score."

## Discussion


## Related Claims
- [AI grading errors concentrate in graphical tasks and include both false positives on incorrect equations and false negatives from misread sketches and labels](ai-grading-failure-modes-graphical-tasks.md) — related
- [GPT-4 generated detailed per-response feedback that was useful for identifying scoring errors and could support personalized student feedback](gpt4-feedback-useful-for-error-identification.md) — related
- [Students encountered usability obstacles: text-recognition errors, feedback-generation delays, and overly complex vocabulary](ai-helper-usability-obstacles.md) — related
- [Despite generally accurate feedback, the LLM's scoring explanations could be unpredictable and prone to logical inconsistency, failing to award points even when citing the correct rubric directive](llm-logical-inconsistency-scoring-feedback.md) — related
- [Given sufficient prompt context, GPT-4 describes student errors in a College Algebra ITS with 87.8% accuracy](gpt4-diagnoses-its-errors-87-8-accuracy.md) — related
- [LLMs show discoverability bias: they accurately identify only high-quality open-ended biology responses and miss nuanced misconceptions](llm-discoverability-bias-open-ended-biology-assessment.md) — related
- [The pass/fail standard produced false positives and a false negative, possibly because the simulator recognizes a specific fixed pathway](foi-test-false-positives-fixed-pathway-limitation.md) — related
- [Automated note feedback system had occasional phrase recognition errors and false positives](automated-feedback-phrase-recognition-limitations.md) — related
- [Students grading practice exams award significantly more points than a professional grader, about 25% more overall](peer-graders-more-lenient-than-professional.md) — related
- [GPT-4 tends to assume feedback is correct when it sounds convincing but incorrectly identifies the student error or provides an invalid suggestion, and has a high false positive rate on the diagnostic label.](gpt4-feedback-evaluation-shortcomings.md) — related
- [Across all feedback generation methods tested, most failures occur because the LLM cannot correctly identify the error in the student's incorrect answer, especially when multiple reasoning steps are required.](llm-failure-identifying-student-error.md) — related
- [Fine-grained rubric grading of entire problems exceeds LLM bookkeeping capabilities, while parts-based grading is more reliable but misses nuances](rubric-granularity-affects-ai-grading-reliability.md) — related
- [Traditional machine learning bias measures fail to transfer to LLM-generated educational content](traditional-bias-measures-fail-for-llm-education.md) — related
- [Qualitative analysis attributes some human–AAG scoring discrepancies to human grading errors such as overlooking a missing zero or incorrect calculation processes](ta-grading-errors-discrepancy-analysis.md) — related
- [TAs found AI suggestions generally accurate and helpful for uncovering overlooked errors, understanding rubrics, and framing feedback](tas-found-ai-suggestions-accurate-and-helpful.md) — reports the opposite
- [In a matched-pair grading protocol, open-weight LLM graders show demographically asymmetric false-negative behaviour against second-language variants, with the most affected grader rejecting 5% of correct second-language answers it accepts in Standard English](llm-grader-asymmetric-false-negatives.md) — related
- [Three AI chatbots scored 80.0% of available marks when answering grade-12 IT exam questions](ai-chatbots-80-percent-exam-marks.md) — related
