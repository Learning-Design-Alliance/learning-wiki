---
type: claim
title: Random Forest and SHAP analyses identify Gamma and Beta band power at temporal and frontal channels (T3, P3, F7, T4, T4, F8, F7) as the most critical features for EEG familiarity classification
description: Random Forest and SHAP analyses identify Gamma and Beta band power at temporal and frontal channels (T3, P3, F7, T4, T4, F8, F7) as the most critical features for EEG familiarity classification
id: gamma-beta-temporal-frontal-familiarity-biomarkers
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-10
evidence_strength: weak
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
    rigour: 2
---

# Random Forest and SHAP analyses identify Gamma and Beta band power at temporal and frontal channels (T3, P3, F7, T4, T4, F8, F7) as the most critical features for EEG familiarity classification

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · associational `r2` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person · recheck by 2029: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Random Forest importances ranked High Gamma (32.2%), Low Gamma (26.2%), and Beta (15.8%) as top spectral features, with temporal and parietal channels (T3, P3, F7, T4) contributing most; SHAP showed higher Gamma/Beta power at T4, F8, F7 drove predictions toward familiar states. [→ Isuru Nanayakkara and Thilina Halloluwa 2026](#isuru-nanayakkara-and-thilina-halloluwa-2026)

## Evidence

### Isuru Nanayakkara and Thilina Halloluwa 2026

Isuru Nanayakkara and Thilina Halloluwa. (2026). Automating Learner Assessment: Benchmarking Machine Learning and Deep Learning Models for EEG-Based Familiarity Prediction. https://arxiv.org/abs/2608.16541 [doi:10.48550/arxiv.2608.16541](https://doi.org/10.48550/arxiv.2608.16541)

`q2 · i?` · `associational · r2`

Interpretability analysis of the 4-class Random Forest (feature importances) and DNN (SHAP values), both trained on the full 4-class configuration; the article reports Gamma and Beta power at temporal-frontal sites driving familiar-state predictions. No effect size is printed.

> "Higher power in the Gamma and Beta bands at T4, F8, and F7 strongly drove the model toward predicting familiar states, neurophysiologically aligning with active memory retrieval processes."

## Discussion


## Related Claims
- [Trial-level spectral features robustly differentiate stimulus domains (faces vs. equations) but no familiarity-driven spectral shift survives FDR correction](domain-robust-familiarity-subtle-univariate-eeg.md) — related
- [Temporal leakage from shuffled neighboring epochs inflates EEG familiarity classification, with peak weighted F1 dropping from 0.9853 (CNN, stratified) to 0.6038 (CNN, Group K-Fold)](temporal-leakage-inflates-eeg-familiarity-classification.md) — related
- [Familiarity recognition is represented by a distributed multivariate spatial-spectral pattern rather than localized single-feature shifts, necessitating multivariate machine learning](multivariate-distributed-familiarity-pattern.md) — related
- [Feature-based model predictive power derives from a large and varied set of features rather than a few dominant variables](feature-importance-spread-across-many-features.md) — related
- [Domain-separated EEG classifiers decode familiarity within each stimulus category, with peak LOGO Mean Recall of 0.8992 for faces-only (HistGradient Boosting) and 0.8670 for equations-only (CNN)](domain-separated-eeg-familiarity-decoding.md) — related
- [EEG-derived temporal flexibility and search information in specific Brodmann areas and frequency bands are associated with simulator task performance](eeg-flexibility-search-information-associated-performance.md) — related
- [MRMR feature ranking identifies occipital alpha PSD as the most discriminative feature, followed by frontal gamma, high-beta, and theta](mrmr-occipital-alpha-top-feature.md) — related
- [Teacher-initiated activities also increased theta power and decreased beta and gamma power, converging with the alpha-based inference of lower wakefulness and attention](theta-beta-gamma-convergent-evidence.md) — related
- [ERP and alpha-band EEG signals decode old vs new faces above chance, with the high-alpha band more discriminative than the low-alpha band](erp-alpha-band-decoding-old-new-faces.md) — related
- [SVM weight topography shows central and parietal electrodes contribute most to decoding, with eyes-focused participants showing more right-central contribution](svm-topography-central-parietal-eyes-right-bias.md) — related
- [VR-trained group shows higher beta and low-gamma EEG power than controls during simulator tasks](dvss-vr-training-higher-beta-low-gamma-psd.md) — related
- [Machine-learning SHAP analysis identifies age and extraversion as the most important single predictors for students, and learning-based memory and motor response capabilities for physicians](shap-single-variable-importance-students-physicians.md) — related
- [The most discriminative EEG features for classroom design lie in theta and alpha band power over centro-parietal and frontal regions, with altered centro-parietal-to-frontal information transfer](theta-alpha-centroparietal-frontal-eeg-design-features.md) — related
- [The authors treat the alpha signal as the attention signal and other signals as noise](alpha-signal-as-attention-signal.md) — related
- [Gamma-band EEG activity during dialogue differs by channel: teacher-dialogue students show stronger gamma at F3, F4, C3 and C4, while ChatGPT-dialogue students show significantly higher gamma at P4 and POz](chatgpt-dialogue-gamma-activity-channel-pattern.md) — related
- [VR-based language learning significantly increases EFL learners' cognitive absorption measured by EEG alpha/beta ratio](vr-increases-efl-cognitive-absorption-eeg.md) — related
