---
type: claim
title: "When LLMs taught a simulated student (another LLM), its exam accuracy rose in mathematics, history and politics but fell in physics, chemistry, biology and geography"
description: "When LLMs taught a simulated student (another LLM), its exam accuracy rose in mathematics, history and politics but fell in physics, chemistry, biology and geography"
id: llm-teaching-effectiveness-varies-by-domain
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-11-05
recheck_by: 2029
sources:
  - id: zheng-li-2026
    resource: "https://doi.org/10.48550/arxiv.2601.21375"
    title: "Zheng Li, Siyao Song, Jingyuan Ma, Rui Li, Ying Zeng, Minghao Li, Zhifang Sui. (2026). TeachBench: A Syllabus-Grounded Framework for Evaluating Teaching Ability in Large Language Models. https://arxiv.org/abs/2601.21375 [doi:10.48550/arxiv.2601.21375](https://doi.org/10.48550/arxiv.2601.21375)"
    author: Zheng Li, Siyao Song, Jingyuan Ma, Rui Li, Ying Zeng, Minghao Li, Zhifang Sui
    q: 2
    i: "?"
    kind: causal
    rigour: 2
  - id: zheng-li-2026-2
    resource: "https://arxiv.org/abs/2601.21375"
    title: "Zheng Li, Siyao Song, Jingyuan Ma, Rui Li, Ying Zeng, Minghao Li, Zhifang Sui. (2026). TeachBench: A Syllabus-Grounded Framework for Evaluating Teaching Ability in Large Language Models. https://arxiv.org/abs/2601.21375"
    author: Zheng Li, Siyao Song, Jingyuan Ma, Rui Li, Ying Zeng, Minghao Li, Zhifang Sui
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# When LLMs taught a simulated student (another LLM), its exam accuracy rose in mathematics, history and politics but fell in physics, chemistry, biology and geography

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r2` · `q2`
> **Currency** · newest study 2026 · checked against its sources 2026-11-05 (automated, 2 of 2 entries) · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across mathematics (evaluated separately) and six additional subjects, the authors rank teaching outcomes for a simulated LLM student strongest in Mathematics, History, and Politics, intermediate in Geography and Biology, and weakest in Physics and Chemistry. [→ Zheng Li 2026](#zheng-li-2026)
`q2 i?` In physics and chemistry the simulated student's accuracy fell after teaching by all three LLM teachers tested: with Qwen3-235B it changed by -6.30 points in Chemistry and -5.65 in Physics, against gains in Politics and History. [→ Zheng Li 2026 (2)](#zheng-li-2026-2)

## Evidence

### Zheng Li 2026

Zheng Li, Siyao Song, Jingyuan Ma, Rui Li, Ying Zeng, Minghao Li, Zhifang Sui. (2026). TeachBench: A Syllabus-Grounded Framework for Evaluating Teaching Ability in Large Language Models. https://arxiv.org/abs/2601.21375 [doi:10.48550/arxiv.2601.21375](https://doi.org/10.48550/arxiv.2601.21375)

`q2 · i?` · `causal · r2`

No human learners took part: the student was a language model, Qwen2.5-7B-Instruct, answering Chinese college entrance exam questions before and after a teaching dialogue. The cross-domain experiment (Table 4) evaluated three teacher models on Biology, Chemistry, Physics, Politics, History, and Geography subsets, read beside the separate mathematics experiment (Table 2), showing "substantial variation in teaching outcomes across domains". Accuracy also fell slightly in Biology (-0.62 to -1.22) and Geography (-2.09 to -2.59).

> "Across domains, we observe a clear performance ranking. Mathematics, History, and Politics exhibit the strongest teaching outcomes, followed by Geography and Biology, while Physics and Chemistry show the weakest performance."

### Zheng Li 2026 (2)

Zheng Li, Siyao Song, Jingyuan Ma, Rui Li, Ying Zeng, Minghao Li, Zhifang Sui. (2026). TeachBench: A Syllabus-Grounded Framework for Evaluating Teaching Ability in Large Language Models. https://arxiv.org/abs/2601.21375

`q2 · i?` · `design · r2`

Table 4 row for Qwen3-235B: accuracy changes of -6.30 in Chemistry and -5.65 in Physics versus +2.95 in Politics and +4.65 in History, illustrating that teaching can reduce the simulated student's accuracy in some domains. Giving the student only the list of knowledge points, with no teaching, produced similar changes (-5.16 in Chemistry, +2.90 in History). Values are descriptive; no significance tests are reported.

> "Qwen3-235B 77.12 -1.22 65.85 -6.30 66.28 -5.65 81.69 2.95 82.03 4.65 77.14 -2.59"

## Discussion


## Related Claims
- [Multi-turn interaction amplifies pedagogical harm: mean harm rises 6-11 percentage points across subjects and pedagogical-relationship harm surges from 17.7% to 77.8%](multi-turn-dialogue-amplifies-tutor-harm.md) — related
- [Harm profiles are subject-dependent: metacognitive harm crosses 90% in all three subjects in multi-turn, peaking at 97.44% for Qwen2.5-32B in Mathematics](tutor-harm-subject-dependent-mitigations.md) — related
- [VietEduQwen improves over its base model across all eight exam subjects, with the largest gains in STEM disciplines, and its residual errors concentrate in multi-step computation and cross-concept integration](vieteduqwen-subject-wise-stem-gains-error-modes.md) — related
- [LLMs struggle most with Chemistry riddles, with best EM accuracy at or below 75% versus above 90% in other subjects](llms-struggle-most-chemistry-nsmq-riddles.md) — related
- [Multi-turn teaching by LLM teacher agents yields larger student gains than knowledge-point exposure alone](multi-turn-teaching-beats-knowledge-point-exposure.md) — related
- [DeepTutor's interactive tutoring gains are stable across five university-level domains, varying only 0.16 points in overall quality](deeptutor-gains-stable-across-five-domains.md) — related
- [Positive subject-specific effects of Medly in Physics, Chemistry and Biology, with no evidence the effect differed across subjects](medly-positive-effects-all-three-science-subjects.md) — related
- [SFT on K12-Train improves out-of-domain subjects (Chinese, Humanities Math), suggesting acquisition of a transferable structurally-grounded answer style](k12-train-cross-subject-transfer.md) — related
- [Concept-mapping effects on science achievement did not differ significantly between physics/earth science (g = 1.040), biology (g = 0.671) and chemistry (g = 0.590)](concept-map-effects-vary-by-science-subject.md) — related
- [In a semester-long crossover experiment with a real teacher, learning scores under jigsaw were not higher than under teaching-as-usual in physics and chemistry](jigsaw-vs-tau-null-semester-e3a.md) — related
- [Flipped classrooms benefit students in STEM subjects such as chemistry, engineering, mathematics, and physics less than students in other subjects](flipped-classroom-smaller-effects-stem-subjects.md) — related
- [Stratified teaching positively affects all seven studied subjects, with larger effects in English, physics, and geography than in chemistry, biology, and mathematics](stratified-teaching-subject-effects-english-physics-geography.md) — related
- [LLM performance was weakest in paediatric urology and testicular cancer and strongest in research methodology and andrology](llm-subspecialty-weaknesses-paediatric-urology-testicular-cancer.md) — a narrower finding that bears on this claim
- [In this cohort, females scored significantly higher in Chinese, English, and Politics, whereas males outperformed females in Mathematics, Physics, Chemistry, Geography, and overall achievement](gender-gap-subject-grades-chinese-cohort.md) — related
- [First-semester engineering students entering universities of applied sciences show widespread mathematics and physics misconceptions on easy science problems](first-semester-engineering-students-widespread-science-misconceptions.md) — related
- [LLM performance on the VNHSGE is higher in language-oriented subjects than in computation-heavy subjects](llm-vnhsge-language-vs-computation-subjects.md) — related
- [Pre-service teachers integrated ChatGPT into lesson plans spanning five science knowledge domains, with biology most frequent (9/29)](chatgpt-lesson-plans-five-science-domains.md) — related
- [RAG mitigates knowledge gaps on topics where LLMs are weak, yielding the largest topic-level gains on Human–Computer Interaction](rag-mitigates-topic-knowledge-gaps-hci.md) — related
- [Models struggle more in pedagogically demanding low-proficiency and low-resource contexts, with smaller models varying more across contexts](l2-bench-context-performance-low-resource.md) — related
- [Students judge infographics most useful in natural science courses and least useful in social science courses](infographics-usefulness-varies-by-discipline.md) — related
- [Mathematics is the school subject most frequently integrated with CT in K-6 (30 of 207 studies, 15%)](mathematics-most-frequent-ct-subject-k6.md) — related
