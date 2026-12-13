---
type: claim
title: With no intended plagiarism present, the PD system still labels short n-gram segments as plagiarized, and the shorter the segment the more susceptible it is to misidentification
description: With no intended plagiarism present, the PD system still labels short n-gram segments as plagiarized, and the shorter the segment the more susceptible it is to misidentification
id: ju-plag-untampered-short-ngram-false-positives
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
  - id: al-thwaib-et-al-2020-3
    resource: "https://doi.org/10.1186/s41239-019-0174-x"
    title: "Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x"
    author: Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi
    q: 2
    i: "?"
    kind: design
    rigour: 2
---

# With no intended plagiarism present, the PD system still labels short n-gram segments as plagiarized, and the shorter the segment the more susceptible it is to misidentification

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study (3 entries) · design `r2` · `q2`
> **Currency** · newest study 2020 · not yet checked against its sources · not reviewed by a person · **overdue for a recheck since 2023**: tool and model accuracy changes quickly

## Subclaims
`q2 i?` Running the PD system on an untampered test dataset showed that short segments get labeled as plagiarized even without intended plagiarism, with susceptibility to misidentification increasing as segment length decreases. [→ Al-Thwaib et al. 2020](#al-thwaib-et-al-2020)
`q2 i?` In the untampered test dataset the system labeled 256 of 586 bigrams as plagiarized (43.68%). [→ Al-Thwaib et al. 2020 (2)](#al-thwaib-et-al-2020-2)
`q2 i?` In the untampered test dataset the system labeled 15 of 618 trigrams as plagiarism, a reported plagiarism rate of 2.43%. [→ Al-Thwaib et al. 2020 (3)](#al-thwaib-et-al-2020-3)

## Evidence

### Al-Thwaib et al. 2020

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

System evaluation of the PD system on an untampered three-page test dataset from a new sociology dissertation, run against the Sociology and Anthropology subcorpus. The authors conclude that "the shorter the segment is, the more susceptible it is to misidentification as an instance of plagiarism".

> "This experiment has demonstrated that when there is no intended plagiarism, a PD system can still label short segments as ‘plagiarized’; the shorter the segment is, the more susceptible it is to misidentification as an instance of plagiarism."

### Al-Thwaib et al. 2020 (2)

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

First experiment on the untampered dataset, run in six n-gram iterations against the Sociology and Anthropology subcorpus. The system labeled 256 of 586 bigrams as plagiarized, "i.e., 43.68%", which the authors attribute to bigrams hardly ever expressing a complete thought.

> "The PD system labeled as ‘plagiarized’ (256) out of the (586) bigrams in the untampered test dataset (i.e., 43.68%) (cf. Table 8)."

### Al-Thwaib et al. 2020 (3)

Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x

`q2 · i?` · `design · r2`

Same untampered-dataset run, trigram iteration. The system labeled 15 of 618 trigrams as plagiarism and "the reported plagiarism rate was 2.43%"; the detected trigrams were found in four dissertations and denote general concepts.

> "When the PD system ran through the trigram segments, it labeled (15) out of the (618) trigrams in the test dataset as instances of plagiarism, i.e., the reported plagiarism rate was 2.43% (cf. Table 8)."

## Discussion


## Related Claims
- [Plagiarism-simulated sentences drawn from sources outside the PD corpus's coverage passed undetected](ju-plag-out-of-corpus-plagiarism-undetected.md) — related
- [The PD system detected all paragraph-level simulated plagiarism injected into the test dataset at n-gram lengths of 3 to 7](ju-plag-paragraph-plagiarism-detection.md) — related
- [Word and n-gram frequency distributions in the JUPlag corpus follow Zipf's law](ju-plag-zipf-law-fit.md) — related
