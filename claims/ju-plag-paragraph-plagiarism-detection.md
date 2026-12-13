---
type: claim
title: The PD system detected all paragraph-level simulated plagiarism injected into the test dataset at n-gram lengths of 3 to 7
description: The PD system detected all paragraph-level simulated plagiarism injected into the test dataset at n-gram lengths of 3 to 7
id: ju-plag-paragraph-plagiarism-detection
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

# The PD system detected all paragraph-level simulated plagiarism injected into the test dataset at n-gram lengths of 3 to 7

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (2 entries) · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` The PD system detected all of the simulated plagiarism contained in two paragraphs injected into the test dataset. [→ Al-Thwaib et al. 2020](#al-thwaib-et-al-2020)
`q2 i?` For trigrams the system labeled 114 segments as plagiarized, comprising 99 trigrams from the plagiarism-simulating paragraphs plus the 15 trigrams already labeled in the untampered dataset. [→ Al-Thwaib et al. 2020 (2)](#al-thwaib-et-al-2020-2)

## Evidence

### Al-Thwaib et al. 2020

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

Second experiment: two paragraphs drawn randomly from the Sociology and Anthropology subcorpus were injected into pages one and two of the test dataset, segmented into 3–7-gram iterations. The system "was able to detect all the simulated plagiarism".

> "The reason is that the PD system was able to detect all the simulated plagiarism and added the number of segments it had labeled as ‘plagiarized’ in the untampered dataset."

### Al-Thwaib et al. 2020 (2)

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

Trigram results of the paragraph simulated-plagiarism experiment. The system "labeled 114 as ‘plagiarized’ trigrams", of which 99 came from the injected paragraphs and 15 were the false positives already observed in experiment I.

> "For instance, the PD system labeled 114 as ‘plagiarized’ trigrams, 99 of which are trigrams in the plagiarism-simulating paragraphs and 15 trigrams labeled as ‘plagiarized’ in the original test dataset as explained in experiment I."

## Discussion


## Related Claims
- [Plagiarism-simulated sentences drawn from sources outside the PD corpus's coverage passed undetected](ju-plag-out-of-corpus-plagiarism-undetected.md) — related
- [With no intended plagiarism present, the PD system still labels short n-gram segments as plagiarized, and the shorter the segment the more susceptible it is to misidentification](ju-plag-untampered-short-ngram-false-positives.md) — related
