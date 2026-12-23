---
type: claim
title: High- and Low-Agency conditions in SQL-Tutor do not differ in learning outcomes, though both improve significantly from pre- to post-test
description: High- and Low-Agency conditions in SQL-Tutor do not differ in learning outcomes, though both improve significantly from pre- to post-test
id: no-agency-effect-sql-tutor-learning
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-10-27
evidence_strength: moderate
newest_evidence: 2019
sources:
  - id: xingliang-chen-antonija-mitrovic-moffat-mathews-2019
    resource: "https://doi.org/10.1007/s40593-019-00179-x"
    title: "Xingliang Chen & Antonija Mitrovic & Moffat Mathews. (2019). Investigating the Effect of Agency on Learning from Worked Examples, Erroneous Examples and Problem Solving. International Journal of Artificial Intelligence in Education (2019) 29:396–424. https://doi.org/10.1007/s40593-019-00179-x"
    author: "Xingliang Chen & Antonija Mitrovic & Moffat Mathews"
    q: 3
    i: 3
    kind: causal
    rigour: 2
---

# High- and Low-Agency conditions in SQL-Tutor do not differ in learning outcomes, though both improve significantly from pre- to post-test

> **Claim** · [All claims](index.md)
> **Evidence** · 1 study · causal `r2` · `q3` · `i3` large
> **Currency** · newest study 2019 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q3 i?` There was no significant interaction between test scores and agency group on learning outcomes. [→ Xingliang Chen & Antonija Mitrovic & Moffat Mathews 2019](#xingliang-chen-antonija-mitrovic-moffat-mathews-2019)
`q3 i3` Participants in both groups improved significantly from pre- to post-test (partial ƞ2 = .661). [→ Xingliang Chen & Antonija Mitrovic & Moffat Mathews 2019](#xingliang-chen-antonija-mitrovic-moffat-mathews-2019)

## Evidence

### Xingliang Chen & Antonija Mitrovic & Moffat Mathews 2019

Xingliang Chen & Antonija Mitrovic & Moffat Mathews. (2019). Investigating the Effect of Agency on Learning from Worked Examples, Erroneous Examples and Problem Solving. International Journal of Artificial Intelligence in Education (2019) 29:396–424. https://doi.org/10.1007/s40593-019-00179-x

`q3 · i3` · `causal · r2`

Repeated measures mixed effects model on pre/post-test scores of 40 participants (20 Low-Agency, 19 High-Agency after outlier removal) in a 100-min SQL-Tutor session. The article reports "no significant interaction", F(1,37) = .002, p = .963, but a significant pre-to-post improvement with the printed effect size partial ƞ2 = .661.

> "There was no significant interaction between the test scores and the group, F(1,37) = .002, p = .963. There was a significant difference in test scores between the pre- and post-test, F(1,37) = 55.56, p < .001, partial ƞ2 = .661"

## Discussion
Problems in the article itself, found on checking this page against it: The between-group test is printed as F(1,37) = 1968.506, p = .094, partial eta squared = .074, which cannot be right (that eta squared implies F of about 2.96); the claims do not use it.

## Related Claims
- [HPK students improved significantly only in the Low-Agency condition, with a large post-test advantage over HPK peers in High-Agency (d = .95)](hpk-improved-only-low-agency.md) — reports the opposite
- [Low Prior Knowledge students achieved significantly higher normalized learning gains than High Prior Knowledge students](lpk-normalized-gain-exceeds-hpk.md) — related
- [The Low-Agency condition produced a significantly different mix of preparatory activities than the High-Agency condition](activity-type-differences-between-conditions.md) — related
- [The first (1998) evaluation of SQL-Tutor showed students learned from the system and found it useful and easy to use](sql-tutor-1998-evaluation-learning.md) — related
- [All conditions achieved significant knowledge gains with no condition, gender, or interaction effects](knowledge-gains-identical-across-conditions.md) — related
