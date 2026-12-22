# How far the claim index can be trusted

`claim-index/` is a model's coding of each claim's evidence, one row per study result
(`scripts/build_claim_index.py`). It is for finding and filtering evidence, never for citing it: the claim page
and its source are the evidence. No person has checked a sample of it, by the maintainer's decision
(2026-12-19), so what follows is two models against each other and a rule against a model. Agreement is not
accuracy: two coders can be wrong the same way. It says which fields a filter can lean on.

Re-measure with the commands at the end; the numbers below were taken on 2026-12-22.

## Coverage

102,382 of 103,370 claims are indexed, with 264,497 coded results. The 988 left out were coded, and the coder
found no study result in them: they rest on descriptive figures such as a sample size or a survey count.

| Field | Results stating it |
|---|---|
| variable, outcome | 100% |
| direction | 91% |
| design | 85% |
| age | 77% |
| setting | 73% |
| duration | 62% |
| knowledge type | 55% |
| timing | 53% |
| population band (derived) | 53% |
| expertise | 21% |

17% of results print an effect size: 48,124 in all, kept as printed with their metric (r 11,069; d 10,574;
beta 8,056; partial eta squared 3,412; an unnamed number 3,220; eta squared 2,689; g 2,617; odds ratio 2,225;
and fewer of the others). 29,793 of them (62%) also appear in the claim page's own evidence entry; the rest
appear only in the coder's reading of the source. 5,811 carry a confidence interval. No metric is converted.

## Two models on the same entries

A second model (`google/gemini-3.7-flash`) re-coded 176 entries of 150 randomly sampled claims (seed
20261219; run `agree-gemini`); 147 entries were coded by both. Compared on each entry's first result:

| Field | Cohen's kappa, all | Agreement where both state a value (n) | One model says "?", the other a value |
|---|---|---|---|
| design | 0.80 | 0.90 (127) | 8% |
| variable | 0.67 | 0.75 (147) | 0% |
| age | 0.66 | 0.94 (103) | 19% |
| setting | 0.62 | 0.84 (96) | 19% |
| outcome | 0.60 | 0.67 (147) | 0% |
| direction | 0.59 | 0.89 (122) | 14% |
| duration | 0.58 | 0.97 (60) | 29% |
| timing | 0.56 | 0.90 (59) | 25% |
| expertise | 0.52 | 1.00 (16) | 16% |
| knowledge type | 0.48 | 0.71 (63) | 23% |

**Reading it.** When both models give a value they mostly agree; most disagreement is over whether the source
states the value at all. So a filter on a stated value (`timing: delayed`, `age: adult`, `design: rct`) is
fairly safe, and treating `?` as "not that value" is not: a `?` often means only that this coder did not find
it. Knowledge type and outcome category are the softest fields.

## Population band: a rule against a model

`population_band` is derived by rule (`build_claim_index.population_band`) from the coded age and the entry's
own words. `scripts/check_population_band.py` asks a model the same question of 200 random entries, from the
entry text alone:

| Sample | Status | Kappa | Agreement where both state a band |
|---|---|---|---|
| seed 20261219 | read to tune the word lists | 0.56 | 0.89 (72/81) |
| seed 20261220 | read to tune the word lists again | 0.52 | 0.89 (70/79) |
| seed 20261221 | drawn after tuning, not read before scoring | 0.64 | 0.93 (88/95) |

The rule is precise and conservative: it says `unknown` where a model would infer a band from wider context.

## Re-measure

```bash
python3 scripts/build_claim_index.py --coverage
python3 scripts/claim_index_agreement.py --models --run agree-gemini
python3 scripts/check_population_band.py --seed 20261221 --report
```
