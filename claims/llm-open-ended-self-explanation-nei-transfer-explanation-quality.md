---
type: claim
title: Open-ended self-explanation with LLM feedback produces significantly higher-quality explanations than control on NEI transfer problems in calculus (β=+11.9 percentage points, p=.030, d=0.44).
description: Open-ended self-explanation with LLM feedback produces significantly higher-quality explanations than control on NEI transfer problems in calculus (β=+11.9 percentage points, p=.030, d=0.44).
id: llm-open-ended-self-explanation-nei-transfer-explanation-quality
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: moderate
newest_evidence: 2026
source_checked: 2026-12-06
sources:
  - id: eason-chen-2026
    resource: "https://doi.org/10.1007/978-3-032-29763-1_42"
    title: "Eason Chen, Xinyi Tang, Yvonne Zhao, Meiyi Chen, Meryam Elmir, Elizabeth McLaughlin, Mingyu Yuan, Yumo Wang, Shyam Agarwal, Jared Cochrane, Jionghao Lin, Tongshuang Wu, and Ken Koedinger. (2026). Practice Less, Explain More: LLM-Supported Self-Explanation Improves Explanation Quality on Transfer Problems in Calculus. arXiv preprint. [doi:10.1007/978-3-032-29763-1_42](https://doi.org/10.1007/978-3-032-29763-1_42)"
    author: Eason Chen, Xinyi Tang, Yvonne Zhao, Meiyi Chen, Meryam Elmir, Elizabeth McLaughlin, Mingyu Yuan, Yumo Wang, Shyam Agarwal, Jared Cochrane, Jionghao Lin, Tongshuang Wu, and Ken Koedinger
    q: 3
    i: 2
    kind: causal
    rigour: 2
---

# Open-ended self-explanation with LLM feedback produces significantly higher-quality explanations than control on NEI transfer problems in calculus (β=+11.9 percentage points, p=.030, d=0.44).

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i2` medium
> **Currency** · newest study 2026 · checked against its sources 2026-12-06 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i2` In a fixed-time between-subjects experiment, the open-ended LLM-feedback condition scored 11.9 percentage points higher than control on NEI transfer open-ended explanations (d=0.44), while menu-based did not differ from control. [→ Eason Chen 2026](#eason-chen-2026)

## Evidence

### Eason Chen 2026

Eason Chen, Xinyi Tang, Yvonne Zhao, Meiyi Chen, Meryam Elmir, Elizabeth McLaughlin, Mingyu Yuan, Yumo Wang, Shyam Agarwal, Jared Cochrane, Jionghao Lin, Tongshuang Wu, and Ken Koedinger. (2026). Practice Less, Explain More: LLM-Supported Self-Explanation Improves Explanation Quality on Transfer Problems in Calculus. arXiv preprint. [doi:10.1007/978-3-032-29763-1_42](https://doi.org/10.1007/978-3-032-29763-1_42)

`q3 · i2` · `causal · r2`

ANCOVA analysis of the N=92 between-subjects experiment (Outcome ~ Pre-test + Condition + Counterbalance) on NEI transfer open-ended explanation quality. The open-ended condition outperformed control with "β=+11.9%, SE=5.8%, t=2.06, p=.030" and d=0.44; menu-based showed no significant difference (β=+4.7%, p=.343).

> "ANCOVA revealed a significant effect: the open-ended condition scored 11.9 percentage points higher than control (β=+11.9%, SE=5.8%, t=2.06, p=.030, 95% CI [1.2%, 22.6%], d=0.44). Menu-based did not differ from control (β=+4.7%, p=.343)."

## Discussion
Problems in the article itself, found on checking this page against it: the printed t=2.06 for the NEI explanation effect gives a two-tailed p of about .042, not the printed .030; still below .05, so the claim stands

## Related Claims

- [The assisting self-explanation prompt effect: assisting prompts elicit high-quality self-explanations and deep understanding](assisting-self-explanation-prompt-effect.md) — the general claim this finding bears on, with the studies behind it

- [Prompted self-explanation improves children's procedural transfer on mathematical equivalence problems regardless of instructional condition, and the benefit persists over a 2-week delay](self-explanation-promotes-transfer-regardless-of-condition.md) — the general claim this finding bears on, with the studies behind it
- [Across all post-test open-ended transfer explanations combined, the open-ended condition shows a marginally significant advantage over control (β=+7.3%, p=.057, d=0.38).](combined-open-ended-transfer-explanation-marginal-advantage.md) — a broader claim this one bears on
- [No significant condition differences appear on transfer multiple-choice answer selection, including NEI transfer MCQ, though the NEI MCQ estimate favored open-ended in the same direction (d=0.26).](no-significant-transfer-mcq-condition-differences.md) — related
- [Open-ended LLM-feedback self-explanation shows no significant advantage over control or menu-based conditions on ordinary post-test problem-solving accuracy in calculus.](no-condition-difference-post-test-problem-solving-accuracy.md) — related
- [Under fixed 60-minute practice time, the open-ended condition completed roughly one-quarter as many problems as control (16.9 vs. 58.9) yet showed similar learning gains (+9.3% vs. +9.4%).](fixed-time-fewer-problems-similar-gains.md) — related
- [An LLM grader using a four-level explanation-quality rubric achieved substantial agreement with human consensus scores (quadratic-weighted κ=0.78).](llm-grader-substantial-agreement-human-consensus.md) — related
