---
type: claim
title: "Text difficulty moderates the effect of explaining modality: oral explaining outperforms written explaining on inference-based questions only for the high-difficult text"
description: "Text difficulty moderates the effect of explaining modality: oral explaining outperforms written explaining on inference-based questions only for the high-difficult text"
id: text-difficulty-moderates-explaining-modality-effect
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-22
evidence_strength: moderate
newest_evidence: 2020
source_checked: 2026-12-24
sources:
  - id: jacob-2019
    resource: "https://doi.org/10.1016/j.learninstruc.2020.101344"
    title: "Jacob, L., Lachner, A., & Scheiter, K. (2020). Learning by explaining orally or in written form? Text complexity matters. *Learning and Instruction, 68*, 101344. Preregistration: https://aspredicted.org/sv3zv.pdf. [doi:10.1016/j.learninstruc.2020.101344](https://doi.org/10.1016/j.learninstruc.2020.101344)"
    author: "Jacob, L., Lachner, A., & Scheiter, K."
    q: 3
    i: "?"
    kind: causal
    rigour: 3
---

# Text difficulty moderates the effect of explaining modality: oral explaining outperforms written explaining on inference-based questions only for the high-difficult text

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r3` · `q3`
> **Currency** · newest study 2020 · checked against its sources 2026-12-24 (automated, 1 of 1 entry) · not reviewed by a person

## Subclaims
`q3 i?` For the high-difficult text, students who explained orally outperformed students who explained in written form on inference-based questions (d = 0.32). [→ Jacob 2019](#jacob-2019)
`q3 i?` The learning activity × text difficulty interaction on inference-based questions was significant, F(2, 111) = 4.67, p = .011, η²p = .023. [→ Jacob 2019](#jacob-2019)

## Evidence

### Jacob 2019

Jacob, L., Lachner, A., & Scheiter, K. (2020). Learning by explaining orally or in written form? Text complexity matters. *Learning and Instruction, 68*, 101344. Preregistration: https://aspredicted.org/sv3zv.pdf. [doi:10.1016/j.learninstruc.2020.101344](https://doi.org/10.1016/j.learninstruc.2020.101344)

`q3 · i?` · `causal · r3`

Mixed factorial ANCOVA on inference-based questions with learning activity as between-students factor and text difficulty as within-students factor, controlling for prior knowledge. The article reports "a significant interaction between learning activity and text difficulty"; planned contrasts showed oral explaining outperformed written explaining, t(111) = 1.81, p = .037, d = 0.32.

> "However, in line with our hypothesis, we found a significant interaction between learning activity and text difficulty, F(2, 111) = 4.67, p = .011, η²p = .023."

## Studies bearing on this claim

<!-- synthesis:start -->
*Do learners learn more from explaining aloud than from explaining in writing?* This table gathers the studies behind this claim and the 3 narrower claims that bear on it: **3 distinct studies** (2 causal, 1 review), `q2`–`q3`, 0 of 3 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Jacob 2019](https://doi.org/10.1016/j.learninstruc.2020.101344) | q3 · causal · r3 | i? | this claim; [After an easier text, oral explaining, written explaining and retrieval practice showed no](low-difficult-text-no-modality-differences.md) (supports) |
| [Jacob Leonie 2021](https://doi.org/10.1371/journal.pone.0250406) | q3 · causal · r3 | i? | [Explaining did not outperform retrieval on comprehension, failing to replicate prior expla](explaining-did-not-outperform-retrieval-null-replication.md) (counts against) |
| [Kobayashi 2022](https://doi.org/10.3389/fpsyg.2022.842668) | q2 · review · r2 | i? | [A review reports that giving instructional explanations benefits learning when they are or](modality-challenge-oral-written-explanations.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Learner Variables
- [Inferencing](../learner-variables/inferencing.md) — outcome: instruction changes it

## Related Claims
- [Generating explanations (oral or written) outperforms retrieval practice on inference-based questions for the high-difficult text](explaining-outperforms-retrieval-high-difficult-text.md) — related
- [After an easier text, oral explaining, written explaining and retrieval practice showed no significant differences in learning outcomes](low-difficult-text-no-modality-differences.md) — related
- [For a difficult text, the advantage of oral over written explaining on inference questions was statistically mediated by more personal references and then more concepts in the explanations](serial-mediation-social-presence-comprehensiveness.md) — related
- [Oral explanations contain more personal references and more concepts than written explanations, but not more elaborations](oral-explanations-more-references-concepts.md) — related
- [Explaining did not outperform retrieval on comprehension, failing to replicate prior explaining effects](explaining-did-not-outperform-retrieval-null-replication.md) — related
- [A review reports that giving instructional explanations benefits learning when they are oral but not when they are written, which it sees as a challenge to the retrieval practice hypothesis](modality-challenge-oral-written-explanations.md) — related
