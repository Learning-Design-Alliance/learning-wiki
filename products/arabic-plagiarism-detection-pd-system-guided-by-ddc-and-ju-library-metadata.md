---
type: product
id: arabic-plagiarism-detection-pd-system-guided-by-ddc-and-ju-library-metadata
title: Arabic plagiarism detection (PD) system guided by DDC and JU Library metadata
description: A preliminary string-matching plagiarism-detection system developed by Eman Al-Thwaib et al.
product_kind: software
status: review
generated:
  by: "process:settle-candidates"
  at: 2026-12-13
---

# Arabic plagiarism detection (PD) system guided by DDC and JU Library metadata

> **Product or Programme** · [All products and programmes](index.md)
> **Evidence** · 3 claims (1 for, 1 mixed, 1 against) · 1 study (1 design), `q2` · 0 of 1 report an effect size · 3 claims rest on one study

## Description
A preliminary string-matching plagiarism-detection system developed by Eman Al-Thwaib et al. that uses the JUPlag corpus, Dewey Decimal Classification, and JU Library metadata to retrieve and filter dissertation sources.

## Components
<!-- A programme's own frameworks, tools, indicators and instruments, as its sources describe them -->
- **Arabic plagiarism detection (PD) system guided by DDC and JU Library metadata for retrieval and discovery of plagiarism**: The PD system is the detection tool the authors implemented to experiment with the JUPlag corpus. As printed, "The PD system is guided by the DDC system and the JU Library’s metadata for retrieval and discovery of plagiarism." A submitted dissertation can be checked either within a specific Dewey category subcorpus or against the entire corpus, and the system reports a plagiarism ratio calculated from detected plagiarized unique n-grams. Experiments showed it detects injected paragraph plagiarism but flags short n-grams in clean text and misses sources outside the corpus. (Eman Al-Thwaib et al. (2020))

### Claims
- [The PD system detected all paragraph-level simulated plagiarism injected into the test dataset at n-gram lengths of 3 to 7](../claims/ju-plag-paragraph-plagiarism-detection.md) [+M]
- [With no intended plagiarism present, the PD system still labels short n-gram segments as plagiarized, and the shorter the segment the more susceptible it is to misidentification](../claims/ju-plag-untampered-short-ngram-false-positives.md) [~M]
- [Plagiarism-simulated sentences drawn from sources outside the PD corpus's coverage passed undetected](../claims/ju-plag-out-of-corpus-plagiarism-undetected.md) [-M]

## Related Products and Programmes
-

## Key Sources
- Eman Al-Thwaib, Bassam H. Hammo and Sane Yagi. (2020). An academic Arabic corpus for plagiarism detection: design, construction and experimentation. International Journal of Educational Technology in Higher Education. https://doi.org/10.1186/s41239-019-0174-x
