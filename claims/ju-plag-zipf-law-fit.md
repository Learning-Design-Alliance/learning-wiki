---
type: claim
title: "Word and n-gram frequency distributions in the JUPlag corpus follow Zipf's law"
description: "Word and n-gram frequency distributions in the JUPlag corpus follow Zipf's law"
id: ju-plag-zipf-law-fit
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-13
evidence_strength: weak
newest_evidence: 2020
sources:
  - id: al-thwaib-et-al-2020
    resource: "https://doi.org/10.1186/s41239-019-0174-x"
    title: "Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x"
    author: Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# Word and n-gram frequency distributions in the JUPlag corpus follow Zipf's law

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` The top 100 n-gram segments in the JUPlag corpus observe Zipf's law, with R-squared values for all trendlines very close to 1. [→ Al-Thwaib et al. 2020](#al-thwaib-et-al-2020)

## Evidence

### Al-Thwaib et al. 2020

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

Log-log scatter plot of the top 100 n-gram segments in JUPlag. The article reports that "the R2 values for all trendlines corresponding to the n-gram segments are very close to 1", indicating excellent fit to Zipf's law.

> "Figure 4 also shows that the R2 values for all trendlines corresponding to the n-gram segments are very close to 1, which again indicates excellent fit of the n-gram segments to Zipf’s law distribution."

## Discussion


## Related Claims
- [The JUPlag corpus contains around 60 million words and 825,363 word types, and its most frequent words are general academic words rather than discipline-specific terms](ju-plag-corpus-word-statistics.md) — related
- [With no intended plagiarism present, the PD system still labels short n-gram segments as plagiarized, and the shorter the segment the more susceptible it is to misidentification](ju-plag-untampered-short-ngram-false-positives.md) — related
