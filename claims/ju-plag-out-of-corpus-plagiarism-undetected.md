---
type: claim
title: "Plagiarism-simulated sentences drawn from sources outside the PD corpus's coverage passed undetected"
description: "Plagiarism-simulated sentences drawn from sources outside the PD corpus's coverage passed undetected"
id: ju-plag-out-of-corpus-plagiarism-undetected
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: moderate
newest_evidence: 2020
recheck_by: 2023
sources:
  - id: al-thwaib-et-al-2020
    resource: "https://doi.org/10.1186/s41239-019-0174-x"
    title: "Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x"
    author: Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi
    q: 2
    i: "?"
    kind: design
    rigour: 2
  - id: al-thwaib-et-al-2020-2
    resource: "https://doi.org/10.1186/s41239-019-0174-x"
    title: "Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x"
    author: Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Plagiarism-simulated sentences drawn from sources outside the PD corpus's coverage passed undetected

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The PD system failed to detect any of the plagiarized n-gram segments of the ten sentences injected from outside the Sociology and Anthropology subcorpus. [→ Al-Thwaib et al. 2020](#al-thwaib-et-al-2020)
`q2 i?` The authors conclude that plagiarism from sources not covered by the PD corpus is likely to pass undetected. [→ Al-Thwaib et al. 2020 (2)](#al-thwaib-et-al-2020-2)

## Evidence

### Al-Thwaib et al. 2020

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

Third experiment: ten plagiarism-simulated sentences of 3 to 7 grams in length, extracted randomly from the JUPlag corpus at large rather than the subcorpus, were injected into the test dataset. The system "failed to detect any of the plagiarized n-gram segments".

> "The table shows the PD system to have failed to detect any of the plagiarized n-gram segments of the sentences that were injected in the test dataset."

### Al-Thwaib et al. 2020 (2)

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

Authors' interpretation of the third experiment, in which injected sentences came from outside the subcorpus scope: "plagiarism from sources not cov- ered by the PD corpus is likely to pass undetected".

> "This demonstrates that plagiarism from sources not cov- ered by the PD corpus is likely to pass undetected."

## Discussion


## Related Claims
- [The PD system detected all paragraph-level simulated plagiarism injected into the test dataset at n-gram lengths of 3 to 7](ju-plag-paragraph-plagiarism-detection.md) — related
- [With no intended plagiarism present, the PD system still labels short n-gram segments as plagiarized, and the shorter the segment the more susceptible it is to misidentification](ju-plag-untampered-short-ngram-false-positives.md) — related
