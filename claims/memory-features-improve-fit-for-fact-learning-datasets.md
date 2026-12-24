---
type: claim
title: Memory-decay-based models fit fact-learning datasets better than models insensitive to memory decay
description: Memory-decay-based models fit fact-learning datasets better than models insensitive to memory decay
id: memory-features-improve-fit-for-fact-learning-datasets
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-09-25
evidence_strength: moderate
newest_evidence: 2021
source_checked: 2026-12-24
recheck_by: 2024
sources:
  - id: philip-i-pavlik-2021
    resource: "https://doi.org/10.1109/TLT.2021.3128569"
    title: "Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569"
    author: Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: philip-i-pavlik-2021-2
    resource: "https://doi.org/10.1109/TLT.2021.3128569"
    title: "Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569"
    author: Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Memory-decay-based models fit fact-learning datasets better than models insensitive to memory decay

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2021 · checked against its sources 2026-12-24 (automated, 2 of 2 entries) · not reviewed by a person · **overdue for a recheck since 2024**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` In the statistics cloze dataset, models with declarative-memory features (models 10-12) significantly improved fit beyond models insensitive to memory decay. [→ Philip I. Pavlik 2021](#philip-i-pavlik-2021)
`q2 i?` In the McGraw Hill dataset, models explicitly tracking decay (models 10-12) did better, with large fit differences between the best and worst models. [→ Philip I. Pavlik 2021 (2)](#philip-i-pavlik-2021-2)

## Evidence

### Philip I. Pavlik 2021

Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569

`q2 · i?` · `design · r2`

Analysis of the statistics cloze dataset (58,316 observations, 478 adult Mechanical Turk participants) with manipulated spacing and multi-day delays. The article reports that "models 10–12) signiﬁcantly improved ﬁt beyond those that were insensitive to memory decay," consistent with the recall task and spacing intervals.

> "Models with features based on theories of declarative memory (models 10–12) significantly improved ﬁt beyond those that were insensitive to memory decay."

### Philip I. Pavlik 2021 (2)

Philip I. Pavlik, Jr., Luke G. Eglington, and Leigh M. Harrell-Williams. (2021). Logistic Knowledge Tracing: A Constrained Framework for Learner Modeling. IEEE Transactions on Learning Technologies. https://doi.org/10.1109/TLT.2021.3128569

`q2 · i?` · `design · r2`

Analysis of the McGraw Hill dataset (124,387 observations, 1047 college students learning fitness and nutrition facts), a task requiring recall more than skill application. The article reports large fit differences between "the best model (model 10)" and "the worst ﬁtting model (model 1)".

> "There were large differences in ﬁt between the best model (model 10) and the worst ﬁtting model (model 1), similar to the cloze dataset."

## Studies bearing on this claim

<!-- synthesis:start -->
*Does a learner model that tracks memory decay since the last review predict recall better than one that ignores it, and for which kinds of material?* This table gathers the studies behind this claim and the 9 narrower claims that bear on it: **3 distinct studies** (1 design, 1 associational, 1 review), `q2`, 0 of 3 with an effect size coded. One row per study, codes as each entry records them; no effect is averaged and no verdict is drawn. Built by `scripts/synthesize_claim.py` from `eval/synthesis/`; a row that looks wrong is fixed on the claim it comes from.

| Study | Design | Effect as recorded | Bears on this claim through |
|---|---|---|---|
| [Philip I. Pavlik 2021](https://doi.org/10.1109/tlt.2021.3128569) | q2 · design · r2 | i? | this claim; [The PPE memory model was the best-fitting model for the Andes physics dataset, with the re](ppe-best-fitting-andes-physics.md) (supports); [Models able to weight performance by recency fit better on the Assistments and KDD dataset](recency-weighting-models-better-assistments-kdd.md) (qualifies); [For Chinese tone learning, simpler models insensitive to memory decay fit as well as or be](simpler-models-sufficient-for-tone-learning.md) (counts against); [No single learner model was best across the six datasets, justifying a broad multi-model a](no-single-learner-model-best-across-datasets.md) (qualifies) |
| [Reddy 2016](https://doi.org/10.1145/2939672.2939850) | q2 · associational · r2 | i? | [In Mnemosyne flashcard log data, adding a delay term improves the recall-prediction perfor](delay-term-improves-exponential-forgetting-curve-recall-prediction.md) (supports); [In Mnemosyne log data, exponential forgetting curve models that include a delay term perfo](exponential-forgetting-models-with-delay-perform-comparably-to-1pl-irt.md) (qualifies); [In Mnemosyne log data, setting memory strength equal to an item's Leitner deck position pr](leitner-deck-position-predicts-recall-better-than-review-count.md) (qualifies); [In Mnemosyne log data, item-specific difficulty parameters outperform a global difficulty ](item-specific-difficulty-helps-only-at-low-and-high-leitner-decks.md) (qualifies) |
| [Shuanghong Shen 2021](https://doi.org/10.48550/arxiv.2105.15106) | q2 · review · r? | i? | [The survey reports, citing Pavlik et al., that no single knowledge tracing model was alway](no-single-knowledge-tracing-model-is-always-best.md) (qualifies) |
<!-- synthesis:end -->

## Discussion


## Related Claims
- [For Chinese tone learning, simpler models insensitive to memory decay fit as well as or better than memory-feature models](simpler-models-sufficient-for-tone-learning.md) — reports the opposite
- [Models able to weight performance by recency fit better on the Assistments and KDD datasets, without explicit memory-decay terms being necessary](recency-weighting-models-better-assistments-kdd.md) — related
- [No single learner model was best across the six datasets, justifying a broad multi-model approach](no-single-learner-model-best-across-datasets.md) — a broader claim this one bears on
- [The PPE memory model was the best-fitting model for the Andes physics dataset, with the recency feature also beneficial](ppe-best-fitting-andes-physics.md) — related
- [The survey reports, citing Pavlik et al., that no single knowledge tracing model was always the best, and that a better model must consider multiple student features and the learning context.](no-single-knowledge-tracing-model-is-always-best.md) — related
- [Declarative knowledge decays more slowly than procedural knowledge](declarative-decays-slower-than-procedural.md) — related
- [In the cloze data, recency of the last verbatim repetition and log counts of correct responses were the strongest predictive features](recency-log-success-predict-cloze-performance.md) — related
