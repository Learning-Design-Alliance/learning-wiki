---
type: claim
title: Learning-oriented prompting gains scaled monotonically with the designed ICAP engagement level of the instruction
description: Learning-oriented prompting gains scaled monotonically with the designed ICAP engagement level of the instruction
id: prompting-gains-scale-icap-engagement
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-11-21
evidence_strength: strong
newest_evidence: 2026
source_checked: 2026-12-17
sources:
  - id: xiao-2026
    resource: "https://doi.org/10.48550/arXiv.2602.16033"
    title: "Xiao, R., Ye, R., Hou, X., Wen, J., Kumar, H., Liut, M., & Stamper, J. (2026). Bridging GenAI policy and practice: Brief instruction improves learning-oriented prompting in an introductory programming course. [doi:10.48550/arXiv.2602.16033](https://doi.org/10.48550/arXiv.2602.16033)"
    author: "Xiao, R., Ye, R., Hou, X., Wen, J., Kumar, H., Liut, M., & Stamper, J."
    q: 3
    i: "?"
    kind: causal
    rigour: "?"
  - id: xiao-2026-2
    resource: "https://doi.org/10.48550/arXiv.2602.16033"
    title: "Xiao, R., Ye, R., Hou, X., Wen, J., Kumar, H., Liut, M., & Stamper, J. (2026). Bridging GenAI policy and practice: Brief instruction improves learning-oriented prompting in an introductory programming course. [doi:10.48550/arXiv.2602.16033](https://doi.org/10.48550/arXiv.2602.16033)"
    author: "Xiao, R., Ye, R., Hou, X., Wen, J., Kumar, H., Liut, M., & Stamper, J."
    q: 3
    i: "?"
    kind: causal
    rigour: "?"
---

# Learning-oriented prompting gains scaled monotonically with the designed ICAP engagement level of the instruction

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · causal `r?` · `q3`
> **Currency** · newest study 2026 · checked against its sources 2026-12-17 (automated, 2 of 2 entries) · not reviewed by a person

## Subclaims
`q3 i?` Mean immediate gains rose from 8 percentage points (Condition 1) to 39 (Condition 2), 45 (Condition 3), and 51 (Condition 4); ANOVA confirmed between-condition differences (F(3,427)=62.4, p<.001), with Conditions 2–4 each exceeding Condition 1 and Condition 4 exceeding Condition 2. [→ Xiao 2026](#xiao-2026)
`q3 i?` The graded pattern persisted at six-week delayed post-test (mean delayed gains 6, 15, 17, and 24 percentage points in Conditions 1–4). [→ Xiao 2026](#xiao-2026)

## Evidence

### Xiao 2026

Xiao, R., Ye, R., Hou, X., Wen, J., Kumar, H., Liut, M., & Stamper, J. (2026). Bridging GenAI policy and practice: Brief instruction improves learning-oriented prompting in an introductory programming course. [doi:10.48550/arXiv.2602.16033](https://doi.org/10.48550/arXiv.2602.16033)

`q3 · i?` · `causal · r?`

Between-condition comparison of immediate learning gains in the RCT (n=431). Conditions 4 and 3 did not differ significantly (p=.08). The ordering predicted by ICAP held at immediate post-test.

> "One-way analysis of variance confirmed significant between-condition differences (F(3,427) =62.4 ,p< .001). Tukey HSD post-hoc tests indicated that Conditions 2–4 each produced significantly greater gains than Condition 1 (all p< .001), and that Condition 4 exceeded Condition 2 (p< .01)"

### Xiao 2026 (2)

Xiao, R., Ye, R., Hou, X., Wen, J., Kumar, H., Liut, M., & Stamper, J. (2026). Bridging GenAI policy and practice: Brief instruction improves learning-oriented prompting in an introductory programming course. [doi:10.48550/arXiv.2602.16033](https://doi.org/10.48550/arXiv.2602.16033)

`q3 · i?` · `causal · r?`

Delayed post-test gains in the same RCT maintained the monotonic ordering across the four conditions at the end of the semester.

> "The same graded pattern persisted at the six-week delayed post-test (mean delayed gains 6, 15, 17, and 24 percentage points in Conditions 1–4; Table 1)."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does teaching people to prompt improve the prompts they write, and does active practice beat a reminder?* This table gathers the studies behind this claim and the 5 narrower claims that bear on it: **5 distinct studies** (3 design, 2 causal), `q1`–`q3`, 1 of 5 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Xiao 2026](https://doi.org/10.48550/arxiv.2602.16033) | q3 · causal · r? | i? | this claim; [Component-level prompting gains were selective: components rarely specified before instruc](component-level-selective-gains.md) (qualifies) |
| [Ruiwei Xiao 2025](https://doi.org/10.48550/arxiv.2506.19107) | q1 · design · r2 | i? | [CS novices' pedagogical prompt writing improved significantly on all six prompt components](pedagogical-prompting-intervention-improves-prompt-writing.md) (supports) |
| [Rohit Mehra 2026](https://doi.org/10.48550/arxiv.2607.06074) | q2 · design · r2 | i? | [A 60-minute session with Prompt Coach significantly improved professional developers' prom](prompt-coach-significant-overall-prompt-quality-gain.md) (supports) |
| [Daniel M. Oppenheimer 2025](https://doi.org/10.1007/s40593-025-00521-6) | q2 · design · r2 | i? | [Students in a scaffolded LLM-collaboration course improved significantly on initial argume](argumentative-writing-gains-scaffolded-llm-assignments.md) (supports) |
| [Mohammad Amanlou 2026](https://doi.org/10.48550/arxiv.2606.01375) | q2 · causal · r2 | i3 | [Prompt-literacy guidance was associated with higher transcript-coded rule-following compli](guided-llm-training-raises-rule-following-compliance.md) (supports) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [All four instructional approaches, including a two-sentence reminder, produced durable learning-oriented prompting gains that persisted six weeks later](brief-instruction-durable-prompting-gains.md) — related
- [Under Procedural ABICAP's assumptions, cognitive load increases monotonically with engagement mode, and constructive practice reinforces connections rather than transferring skill immediately](abicap-two-assumptions.md) — related
- [Final examination performance did not differ between conditions, placing a boundary at the pathway from prompting skill to achievement](final-exam-null-difference.md) — related
- [Constructive learning beats active and passive learning](constructive-learning-beats-active-passive.md) — a broader claim this one bears on
- [In math problem solving, unassisted post-task test accuracy was highest after a tutor-plus-peers LLM arrangement, significantly above no agents and peers alone but not significantly above a tutor alone](tutor-plus-peers-strongest-unassisted-math-accuracy.md) — related
- [Students in every condition sustained voluntary pedagogical prompting use above once per week, and confidence grew in step with skill](voluntary-use-confidence-gains.md) — related
- [Confidence gains were larger in the instructed conditions and correlated with prompting skill gains, but did not spill over into final examination performance](prompting-confidence-gains-track-skill-not-exam.md) — related
- [Prompting gains scaled monotonically with the designed ICAP engagement level, with Conditions 2–4 each exceeding the brief reminder and Condition 4 exceeding Condition 2](prompting-gains-scale-with-icap-engagement-level.md) — possibly the same claim (merge candidate)
