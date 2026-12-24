---
type: claim
title: In-context learning did not consistently improve LLM annotation reliability over zero-shot prompting for engagement coding
description: In-context learning did not consistently improve LLM annotation reliability over zero-shot prompting for engagement coding
id: icl-no-better-than-zero-shot-engagement-coding
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-11
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: lan-anh-do-2026
    resource: "https://doi.org/10.48550/arxiv.2607.28651"
    title: "Lan Anh Do, Hanling Jiang, Shuchin Aeron, Ayanna K. Thomas. (2026). Measuring Cognitive Engagement in Collaborative Discourse with an Extended ICAP Framework: Comparing Human Annotation, In-Context Learning, and Reflective LLM Agents. https://arxiv.org/abs/2607.28651 [doi:10.48550/arxiv.2607.28651](https://doi.org/10.48550/arxiv.2607.28651)"
    author: Lan Anh Do, Hanling Jiang, Shuchin Aeron, Ayanna K. Thomas
    q: 2
    i: "?"
    kind: causal
    rigour: 2
---

# In-context learning did not consistently improve LLM annotation reliability over zero-shot prompting for engagement coding

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Across criteria versions and models, ICL and zero-shot prompting produced similar agreement, and zero-shot sometimes slightly outperformed ICL. [→ Lan Anh Do 2026](#lan-anh-do-2026)

## Evidence

### Lan Anh Do 2026

Lan Anh Do, Hanling Jiang, Shuchin Aeron, Ayanna K. Thomas. (2026). Measuring Cognitive Engagement in Collaborative Discourse with an Extended ICAP Framework: Comparing Human Annotation, In-Context Learning, and Reflective LLM Agents. https://arxiv.org/abs/2607.28651 [doi:10.48550/arxiv.2607.28651](https://doi.org/10.48550/arxiv.2607.28651)

`q2 · i?` · `causal · r2`

Null comparison within the same annotation study: for GPT-5.2 and GPT-4o under human-refined criteria, ICL and zero-shot QWK values were closely matched (e.g., GPT-5.2 Cri-V1 overall 0.631 ICL vs 0.629 zero-shot), a null result with no printed effect size.

> "Differences between ICL and zero-shot prompting were also modest and sometimes favored zero-shot, indicating that few-shot prompting with human examples did not consistently improve human–machine reliability on this task."

## Discussion


## Related Claims
- [Agent-refined frameworks improved cross-model agreement but remained below the human-refined framework and varied across foundation models](agent-refined-frameworks-below-human-refined.md) — related
- [Curricular chain-of-thought prompting improves competency-classification accuracy over zero-shot, with gains concentrated in larger models, while definition-based prompting does not improve performance](curricular-cot-improves-accuracy-larger-models.md) — related
- [Adding regex-based rules to few-shot LLM labeling improves agreement with human annotation (0.818 to 0.852 overall)](regex-rules-improve-fewshot-llm-labeling-accuracy.md) — related
- [Machine–machine agreement exceeds human–machine agreement but remains below human–human agreement](machine-machine-above-human-machine-below-human-human.md) — related
- [Few-shot prompting does not improve diagnostic F1 or accuracy but reduces evidence over-attribution and false-attribution](few-shot-prompting-no-f1-gain-reduces-overattribution.md) — related
- [Gemini 2.0 Flash validated as a reliable LLM annotator of feedback focus types](gemini-flash-reliable-feedback-focus-annotator.md) — related
- [Few-shot prompting does not uniformly improve LLM performance and can degrade subskill mastery estimates, most notably for phonology](few-shot-prompting-degrades-phonology-mastery.md) — a narrower finding that bears on this claim
- [The human-refined framework improved human agreement substantially but produced only modest gains for ICL-based LLM annotation](human-refined-framework-gains-humans-not-llms.md) — related
- [Few-shot prompting modestly improves LLM-human score agreement, inconsistently across datasets and models](few-shot-prompting-inconsistent-grading-gains.md) — related
- [Lower model performance on Prompt 2 tracks poor inter-annotator agreement (QWK 0.560 vs 0.758)](prompt2-low-performance-tracks-annotator-agreement.md) — related
- [In detecting teacher questions with zero-shot GPT-3.5-turbo, chain-of-thought prompting had slightly higher F1 and precision than Self-Ask but slightly lower recall and balanced accuracy](cot-outperforms-self-ask-zero-shot.md) — related
- [Few-shot with chain-of-thought prompting achieves the best concordance with human expert ratings for all tested LLMs](few-shot-cot-best-concordance-human-experts.md) — related
- [CoT + few-shot prompting delivers high accuracy with minimal computational overhead, offering an efficient alternative to multi-agent frameworks](cot-few-shot-efficient-alternative.md) — related
- [Prompt refinement significantly improves GPT-3.5 agreement with human rater 1 but not, statistically, with rater 2](scaffolded-cot-significance-by-rater.md) — related
- [Prompting technique effects are task-dependent: few-shot and self-consistency help, while chain-of-thought helps praise detection but hurts error recognition](prompting-techniques-task-dependent-tutor-moves.md) — related
- [Chain-of-thought prompting modestly improves case consistency and completeness but reduces controlled disclosure](cot-prompting-reduces-controlled-disclosure.md) — related
- [Few-shot prompting substantially improves Talk Move classification for some models (Claude 4.5 Opus κ 0.48→0.58; Gemini 2.5 Pro 0.38→0.57) but yields minimal gains for GPT-5 and o3](few-shot-prompting-gains-heterogeneous-llm.md) — related
- [Doing Mathematics task accuracy remained low from pre-test to post-test in one single-group pre-post study with no comparison group involving few-shot prompting; the authors discussed central-tendency bias and shortcut learning](few-shot-fails-doing-mathematics-tasks.md) — related
- [Few-shot prompting with two exemplars per cognitive-demand category improved both AI tools' classification accuracy (Gemini 58% to 67%; Coteach 50% to 75%)](few-shot-prompting-improves-math-task-classification.md) — related
- [Few-shot prompting produced minimal change in relative model rankings, with Llama showing marked improvement](few-shot-prompting-minimal-ranking-change.md) — related
- [K-means clustering found inconsistent relationships between attention/engagement levels and score improvement, with lower attention or engagement sometimes associated with larger gains](kmeans-attention-engagement-improvement-inconsistent.md) — related
- [Chain-of-thought prompting is significantly negatively associated with LLM–human agreement on TOEFL11 (β = −0.091)](cot-prompting-lower-llm-agreement-toefl11.md) — related
- [Adding a persona, author names, a definition or instructions to a zero-shot prompt made no reliable overall difference to how well language models' essay coding correlated with human coding](prompt-type-minimal-impact-llm-coding.md) — related
