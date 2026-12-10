---
type: claim
title: Trial-level spectral features robustly differentiate stimulus domains (faces vs. equations) but no familiarity-driven spectral shift survives FDR correction
description: Trial-level spectral features robustly differentiate stimulus domains (faces vs.
id: domain-robust-familiarity-subtle-univariate-eeg
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: moderate
newest_evidence: 2026
recheck_by: 2029
sources:
  - id: isuru-nanayakkara-and-thilina-halloluwa-2026
    resource: "https://doi.org/10.48550/arxiv.2608.16541"
    title: "Isuru Nanayakkara and Thilina Halloluwa. (2026). Automating Learner Assessment: Benchmarking Machine Learning and Deep Learning Models for EEG-Based Familiarity Prediction. https://arxiv.org/abs/2608.16541 [doi:10.48550/arxiv.2608.16541](https://doi.org/10.48550/arxiv.2608.16541)"
    author: Isuru Nanayakkara and Thilina Halloluwa
    q: 2
    i: "?"
    kind: associational
    rigour: 1
---

# Trial-level spectral features robustly differentiate stimulus domains (faces vs. equations) but no familiarity-driven spectral shift survives FDR correction

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r1` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` FDR-corrected Welch's t-tests on trial-aggregated PSD features found robust domain differences (e.g., F4 Low Gamma, t(35)=5.14, p_FDR=0.0013) but no familiarity contrast surviving correction (minimum adjusted p=0.195). [→ Isuru Nanayakkara and Thilina Halloluwa 2026](#isuru-nanayakkara-and-thilina-halloluwa-2026)

## Evidence

### Isuru Nanayakkara and Thilina Halloluwa 2026

Isuru Nanayakkara and Thilina Halloluwa. (2026). Automating Learner Assessment: Benchmarking Machine Learning and Deep Learning Models for EEG-Based Familiarity Prediction. https://arxiv.org/abs/2608.16541 [doi:10.48550/arxiv.2608.16541](https://doi.org/10.48550/arxiv.2608.16541)

`q2 · i?` · `associational · r1`

Trial-level aggregation (N=37 independent trials) with two-sample Welch's t-tests and Benjamini-Hochberg FDR correction across 84 features; the article reports robust domain differences in Gamma features. No standardized effect size is printed.

> "Multiple frontal and occipital Gamma band features survived the FDR correction, such as F4 Low Gamma (Mean Eq = 0.317, Mean Face = 0.120, Welch's t(35) =5.14,p raw <0.0001,p FDR =0.0013)"

## Discussion


## Related Claims
- [Familiarity recognition is represented by a distributed multivariate spatial-spectral pattern rather than localized single-feature shifts, necessitating multivariate machine learning](multivariate-distributed-familiarity-pattern.md) — related
- [Domain-separated EEG classifiers decode familiarity within each stimulus category, with peak LOGO Mean Recall of 0.8992 for faces-only (HistGradient Boosting) and 0.8670 for equations-only (CNN)](domain-separated-eeg-familiarity-decoding.md) — related
- [Trial-independent EEG familiarity classification remains statistically significantly above chance for the 4-class, equations-only, and faces-only tasks under Bonferroni-corrected permutation tests](trial-independent-eeg-familiarity-above-chance.md) — related
- [Random Forest and SHAP analyses identify Gamma and Beta band power at temporal and frontal channels (T3, P3, F7, T4, T4, F8, F7) as the most critical features for EEG familiarity classification](gamma-beta-temporal-frontal-familiarity-biomarkers.md) — related
- [Temporal leakage from shuffled neighboring epochs inflates EEG familiarity classification, with peak weighted F1 dropping from 0.9853 (CNN, stratified) to 0.6038 (CNN, Group K-Fold)](temporal-leakage-inflates-eeg-familiarity-classification.md) — related
- [Self-rated LLM familiarity is a weaker secondary intake signal, surviving Holm correction for three of five outcomes with a bottom-anchored pattern](llm-familiarity-weaker-secondary-intake-signal.md) — related
- [Offloading is decodable from metacognitive monitoring and control brain processes](neural-metacognitive-decoding-offloading.md) — related
- [ERP and alpha-band EEG signals decode old vs new faces above chance, with the high-alpha band more discriminative than the low-alpha band](erp-alpha-band-decoding-old-new-faces.md) — related
- [VR-trained group shows higher beta and low-gamma EEG power than controls during simulator tasks](dvss-vr-training-higher-beta-low-gamma-psd.md) — reports the opposite
- [The authors treat the alpha signal as the attention signal and other signals as noise](alpha-signal-as-attention-signal.md) — related
- [The overall pattern of associations between interaction patterns and AI knowledge outcomes was unlikely to have occurred by chance](correlation-pattern-nonrandom-monte-carlo.md) — related
- [The mediated-learning advantage persists after equating name familiarity through association training (Experiment 2)](mediated-learning-advantage-persists-after-name-familiarity-control.md) — related
