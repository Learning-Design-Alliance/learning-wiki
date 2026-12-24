---
type: claim
title: "LLM-based essay grading is not fully reproducible: repeated ChatGPT sessions on the same submissions show only moderate consistency (Krippendorff's alpha 0.625)"
description: "LLM-based essay grading is not fully reproducible: repeated ChatGPT sessions on the same submissions show only moderate consistency (Krippendorff's alpha 0.625)"
id: llm-grading-session-variability-limited-reproducibility
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-24
recheck_by: 2029
sources:
  - id: brevik-a-2026
    resource: "https://doi.org/10.3389/feduc.2026.1904452"
    title: "Brevik A, Jerpseth H and Lafontan SR (2026). Large language models as grading assistants in public health education: a method-comparison study of essay-style exam assessment. Front. Educ. 11:1904452. https://doi.org/10.3389/feduc.2026.1904452"
    author: Brevik A, Jerpseth H and Lafontan SR
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# LLM-based essay grading is not fully reproducible: repeated ChatGPT sessions on the same submissions show only moderate consistency (Krippendorff's alpha 0.625)

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` ChatGPT grading the same submissions on five different days yielded Krippendorff's alpha 0.625, indicating moderate session-to-session variation. [→ Brevik A 2026](#brevik-a-2026)

## Evidence

### Brevik A 2026

Brevik A, Jerpseth H and Lafontan SR (2026). Large language models as grading assistants in public health education: a method-comparison study of essay-style exam assessment. Front. Educ. 11:1904452. https://doi.org/10.3389/feduc.2026.1904452

`q2 · i?` · `design · r2`

Repeated single-file grading by ChatGPT on five different days (Table 3 last row: alpha 0.625, 95% CI 0.445–0.735). The authors state this "is not particularly convincing" and that variation "seems higher for the middle grades than for high and low grades" (Figure 2).

> "A Krippendorf's alpha of 0.63 for ChatGPT performing the same assessment on five different days is not particularly convincing, suggesting that the average or median of multiple assessments would be a prudent step in the real-world implementation of LLM-assisted grading of non-STEM university courses"

## Studies bearing on this claim

<!-- synthesis:start -->
*Does an AI marker give the same work the same mark each time it is asked?* This table gathers the studies behind this claim and the 7 narrower claims that bear on it: **8 distinct studies** (5 design, 2 causal, 1 associational), `q1`–`q3`, 0 of 8 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Brevik A 2026](https://doi.org/10.3389/feduc.2026.1904452) | q2 · design · r2 | i? | this claim |
| [Tongxi Liu 2026](https://doi.org/10.1016/j.caeai.2026.100565) | q2 · associational · r1 | i? | [In one study of repeated LLM scoring of 60 IELTS essays, Gemini 2.5 Flash was moderately r](llm-essay-scoring-reliability-stratification.md) (supports) |
| [Zhongzhou Chen and Tong Wan 2024](https://doi.org/10.1119/perc.2024.pr.chen) | q1 · design · r2 | i? | [Preliminary re-testing found scaffolded COT unstable across runs while GPT-4o in chat mode](gpt4o-chat-mode-detailed-rubric-reliability.md) (qualifies) |
| [Noof Abdullah Saad Shaif 2026](https://doi.org/10.2196/103891) | q3 · design · r2 | i? | [Repeat AI scoring of the same transcripts is stable for history taking and total score but](ai-scoring-repeat-stability-communication-weaker.md) (qualifies) |
| [Jan Cvengros and Gerd Kortemeyer 2026](https://doi.org/10.1007/s44163-026-01606-4) | q2 · design · r2 | i? | [AI grading of the exam is highly stable across five independent runs at the total-score le](ai-grading-run-to-run-reliability-icc.md) (counts against) |
| [Stadler P 2026](https://doi.org/10.2196/94666) | q2 · design · r2 | i? | [Large closed-weights LLMs show high test-retest reliability when scoring clinical summary ](llm-high-test-retest-reliability-summary-statement-scoring.md) (counts against) |
| [Jingwen Bai 2026](https://doi.org/10.1145/3772318.3790539) | q2 · causal · r1 | i? | [iRULER's LLM-as-a-judge scoring showed high intra-model reliability and moderate-to-substa](iruler-scoring-reliability-expert-agreement.md) (counts against) |
| [Baicheng Lin 2026](https://doi.org/10.48550/arxiv.2608.01783) | q2 · causal · r2 | i? | [Self-Consistency is the most reproducible strategy across repeated runs yet agrees less wi](sc-repeatable-but-weaker-agreement.md) (counts against) |
<!-- synthesis:end -->

## Discussion

## Related Claims

- [On two test items, AI graders agree well with the gold label on most of the best and worst answers and are usually more than two categories off on mid-range answers](ai-mid-range-scoring-degradation-u-shape.md) — the general claim this finding bears on, with the studies behind it
- [Gemini and Gemini Pro show the highest internal grading consistency across file upload volumes, with no clear monotonic lost-in-the-middle effect](gemini-highest-consistency-across-file-volumes.md) — related
- [Under single-pass deployment, Fs+CoT prompting yields the strongest agreement with teacher mean scores for music-analysis essay scoring (r = 0.795, ICC (2,1) = 0.657)](fscot-strongest-teacher-agreement-run1.md) — related
- [ChatGPT in thinking mode shows the strongest agreement with human examiners on essay-style exam grading (weighted kappa 0.718)](chatgpt-thinking-mode-strongest-human-grading-agreement.md) — related
- [Prompting strategy influenced ChatGPT-4 performance, with Resident prompts most consistent and Specialist prompts showing significantly different response patterns](prompting-strategy-influences-chatgpt-pes-performance.md) — related
- [Blinded mQSAT reviewers showed only slight-to-moderate interrater agreement, suggesting assessment tools need cross-modality validation](mqsat-cross-modality-interrater-reliability.md) — related
- [Prompt specificity does not reduce ChatGPT's performance variance in essay evaluation](prompt-specificity-does-not-reduce-chatgpt-variance.md) — related
