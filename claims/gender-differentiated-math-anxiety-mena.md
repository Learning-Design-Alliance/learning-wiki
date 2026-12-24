---
type: claim
title: "Girls had slightly higher predicted mathematics anxiety than boys; self-efficacy and persistence predicted lower anxiety about equally for both, while bullying predicted higher anxiety more steeply for girls"
description: "Girls had slightly higher predicted mathematics anxiety than boys; self-efficacy and persistence predicted lower anxiety about equally for both, while bullying predicted higher anxiety more steeply for girls"
id: gender-differentiated-math-anxiety-mena
status: review
generated:
  by: "process:wiki-ingest"
  at: 2026-12-23
evidence_strength: moderate
newest_evidence: 2026
sources:
  - id: allohibi-o-2026
    title: Allohibi O 2026
    q: 2
    i: "?"
    kind: associational
    rigour: 3
  - id: allohibi-o-2026-2
    title: Allohibi O 2026 (2)
    q: 2
    i: "?"
    kind: associational
    rigour: 3
  - id: allohibi-o-2026-3
    title: Allohibi O 2026 (3)
    q: 2
    i: "?"
    kind: associational
    rigour: 3
---

# Girls had slightly higher predicted mathematics anxiety than boys; self-efficacy and persistence predicted lower anxiety about equally for both, while bullying predicted higher anxiety more steeply for girls

> **Claim** · [All claims](index.md)
> **Evidence** · 3 studies · 3 associational `r3` · `q2`
> **Currency** · newest study 2026 · not yet checked against its sources · not reviewed by a person

## Subclaims
`q2 i?` Being female shifted predicted anxiety upward by +0.045 index units on average and being male downward by −0.056, conditional on all other predictors. [→ Allohibi O 2026](#allohibi-o-2026)
`q2 i?` Competence and persistence predicted lower anxiety about equally for girls and boys (slope ratios 1.04 for formal/applied self-efficacy, 0.91 for persistence, 1.09 for reasoning self-efficacy, 0.96 for achievement). [→ Allohibi O 2026 (2)](#allohibi-o-2026-2)
`q2 i?` The predicted rise in anxiety per unit of bullying victimization was 1.9 times steeper for girls than boys, and growth mindset and homework-time slopes were 1.5 times stronger for girls. [→ Allohibi O 2026 (3)](#allohibi-o-2026-3)

## Evidence

### Allohibi O 2026

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r3`

SHAP gender stratification on the test set: the article reports the main effect of gender on predicted anxiety with a net conditional gap of "about 0.10 units attributable to gender alone".

> "being female shifted predicted anxiety upward by +0.045 index units on average, while being male shifted it downward by −0.056, a net gap of about 0.10 units attributable to gender alone, conditional on all 49 other predictors"

### Allohibi O 2026 (2)

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r3`

SHAP dependence plots for the four leading predictors coloured by gender, with gender-specific local slopes. The article interprets the near-superposition of girls' and boys' point clouds as gender-invariant operation of the competence-engagement core.

> "local slope ratios (girls/boys) of 1.04 for formal/applied self-efficacy, 0.91 for persistence, 1.09 for reasoning self-efficacy, and 0.96 for achievement (Table 5): the protective machinery of competence operates essentially identically for both genders"

### Allohibi O 2026 (3)

Allohibi O (2026) What predicts adolescents' mathematics anxiety in the Middle East and North Africa? An interpretable machine learning analysis of six Arab education systems in PISA 2022. Front. Psychol. 17:1929157. https://doi.org/10.3389/fpsyg.2026.1929157

`q2 · i?` · `associational · r3`

Gender-stratified SHAP slope ratios with nonparametric bootstrap 95% CIs (2,000 replicates). All four reported intervals exclude 1; exposure to reasoning-oriented tasks weighed more heavily on boys (ratio 0.70, CI [0.65, 0.74]).

> "the anxiety penalty per unit of bullying victimization was 1.9 times steeper for girls than boys (bootstrap 95% CI [1.75, 2.11]), growth mindset's negative slope was 1.5 times stronger for girls (CI [1.42, 1.59]), and mathematics homework time was 1.5 times more anxiety-laden for girls (CI [1.42, 1.62])"

## Discussion
Problems in the article itself, found on checking this page against it: The text says the top three predictors carry more weight than the next twelve combined, but Table 4's mean |SHAP| values sum to 0.436 for the three and 0.557 for the twelve.

## Related Claims
- [All six Arab systems scored above the OECD mean on mathematics anxiety, with girls reporting higher anxiety than boys in five of six systems](elevated-math-anxiety-arab-systems-gender-gap.md) — related
- [Females show more mathematics anxiety than males despite similar performance, and mathematics anxiety independently predicts girls' performance after controlling for test anxiety](gender-differences-math-anxiety-girls-performance.md) — a broader claim this one bears on
- [Girls show less confidence and interest in math and science from early adolescence, and a strong math/science self-concept predicts course choice and performance for both genders](girls-confidence-interest-gap-self-concept-predicts-choices.md) — related
- [Girls' mathematics self-concept was significantly lower than boys' and the gap persisted throughout the intervention](girls-math-self-concept-lower-persisted.md) — related
- [Mathematics self-efficacy, effort and persistence, and reasoning self-efficacy are the leading conditional predictors of mathematics anxiety, outweighing structural and demographic variables](self-efficacy-dominant-predictor-math-anxiety-mena.md) — related
