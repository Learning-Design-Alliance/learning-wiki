---
type: claim
title: "A set-based transformer for knowledge tracing predicted students' next answers slightly better than 22 earlier models on seven of eight public datasets"
description: "A set-based transformer for knowledge tracing predicted students' next answers slightly better than 22 earlier models on seven of eight public datasets"
id: ktst-state-of-the-art-auc-pykt-benchmark
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-09
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: kai-neubauer-2026
    resource: "https://jedm.educationaldatamining.org/index.php/JEDM/article/view/961"
    title: "Neubauer, K., Rudolph, Y., & Brefeld, U. (2026). Principled Transformers for Predictive Performance in Knowledge Tracing. Journal of Educational Data Mining, 18(1), 89-112. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/961"
    author: "Neubauer, K., Rudolph, Y., & Brefeld, U."
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# A set-based transformer for knowledge tracing predicted students' next answers slightly better than 22 earlier models on seven of eight public datasets

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` KTST had the highest AUC on seven of eight datasets, from 0.635 on POJ to 0.853 on AL2005, ahead of the best earlier model by about 0.003 to 0.012; on Statics2011 AKT was highest (0.831 against 0.829) with no reliable difference detected. [→ Kai Neubauer 2026](#kai-neubauer-2026)

## Evidence

### Kai Neubauer 2026

Neubauer, K., Rudolph, Y., & Brefeld, U. (2026). Principled Transformers for Predictive Performance in Knowledge Tracing. Journal of Educational Data Mining, 18(1), 89-112. https://jedm.educationaldatamining.org/index.php/JEDM/article/view/961

`q2 · i?` · `design · r2`

The authors' own evaluation of their model on the pyKT framework with eight publicly available datasets of student responses and 22 baselines they re-ran (not all on every dataset); KTST (mean), (unique), and (MHSA) were compared against baselines using one-sided paired t-tests with Holm-Bonferroni correction (alpha = 0.01), only for KTST (mean). The article reports "state-of-the-art AUC results on all datasets except Statics2011". On accuracy, KTST (mean) was not the highest on Statics2011 or AS2015. The outcome is prediction of the next response; no effect on learning was tested, and the authors note the model gives no directly interpretable estimate of what a student knows.

> "KTST models achieve state-of-the-art AUC results on all datasets except Statics2011. For accuracy, the results are similar."

## Discussion


## Related Claims
- [A knowledge-tracing model that treats a question's knowledge components as one set beat AKT, which repeats the question for each component, by most where questions carry several components](ktst-gains-largest-high-kc-ratio-datasets.md) — a narrower finding that bears on this claim
- [Self-attentive knowledge tracing predicted students' answers no better than Deep Knowledge Tracing on any of nine tutoring datasets, contrary to an earlier report of large gains](sakt-underperforms-dkt-all-datasets.md) — related
- [Bayesian knowledge tracing extended with problem difficulty, student ability or skill discovery predicts student answers within 0.04 AUC of the best published model on seven of eight datasets](bkt-extensions-close-to-state-of-art-auc.md) — related
- [Under one standardised evaluation, most deep knowledge-tracing models published after the original DKT do not beat it, and a common KC-level evaluation shortcut inflates reported accuracy](newer-deep-kt-models-rarely-beat-dkt-standard-protocol.md) — related
