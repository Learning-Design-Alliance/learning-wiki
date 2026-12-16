# Research observations — schema (version 2)

> **Revised 2026-09-11** when the research layer landed (`research/SCHEMA.md`).
> Three additive fields — `study.release`, `observations[].analysis_ref` and a
> newly **required** `appears_in[].bearing` — and `appears_in[].anchor` became
> optional. The version stays 2: nothing about the three levels changed, and a
> file written before the revision fails loudly on the missing `bearing` rather
> than being read wrongly.

A claim page argues something. An **observation** records the configuration that
argument rests on.

`d = .78` is not a weight between two concepts. It is one measurement, of one
configuration, on one population, against one comparison, at one point in time.

```
intervention/configuration + population + context + comparison + measurement + time
    → observed outcome/effect
```

> Field reference below. The rationale, and the reading of the existing code that
> produced it, is in `scripts/observation_lib.py`.

---

## The governing rule

> **Put information at the lowest level at which it actually varies, and preserve
> observations at the grain at which the source actually reports them.**

That one rule explains every placement in this schema, and settles the questions
it got wrong first time round:

- **total corpus N** varies per study → `evidence_base`; **analysed N** varies per
  result → the observation;
- **`k`** varies per pooled estimate (9 for knowledge, 2 for surgical skills, from
  one corpus of 23) → the result;
- **arms and comparisons** vary per *contrast* rather than per study or per result
  → between the two;
- an arm has **no fixed role**, because whether it is the intervention or the
  comparator varies *by comparison* — see below;
- and a pooled estimate over heterogeneous comparators **stays one observation**,
  because that is the grain the source reports, with the heterogeneity recorded
  structurally rather than normalised into effects nobody measured.

---

## Why version 2: source, evidence base, observations

v1 had **two** levels — a `study` whose `population` / `context` / `intervention`
were assumed **singular**, and the observations under it. That middle assumption
is a *primary-study* assumption. It broke the moment a meta-analysis and a
three-arm trial were put through it, in nine places:

| # | Fact that had to be recorded | v1 slot |
|---|---|---|
| 1 | 23 studies pooled | `population.n` (an int meaning participants) |
| 2 | 3371 participants across those 23 | **none** — one int, two facts |
| 3 | 19/23 high-income, 3/23 upper-middle, 1/23 lower-middle | **none** — `population.description` flattens a distribution |
| 4 | Random-effects, RoB-2, GRADE, PRISMA, 8 databases, 85,755 screened | **none** |
| 5 | I² = 66%; GRADE moderate; no prediction interval | **none** |
| 6 | Subgroup analyses *attempted and precluded* | **none** — `unreported` loses the attempt, absent loses that anyone looked |
| 7 | k = 9 for knowledge, k = 2 for surgical skills, from a corpus of 23 | **none** — and k on the *study* is wrong for every observation in it |
| 8 | Three arms: baseline, unenhanced, enhanced | `intervention` (singular) |
| 9 | Comprehension analysed on 62 of 67 randomised | `population.n` (the study's, not the result's) |

So the levels are now **three**:

```
study          the SOURCE — what the report is, and by what method it produced
               results. `synthesis:` appears iff it pools other people's work.
evidence_base  what the results are ABOUT — who or what was counted, in what
               population and context, and the ARMS the source contrasts.
observations   the individual results — each naming one comparison of arms, at
               one time, on one outcome, with its own analysed sample.
```

### The abstraction that makes one schema fit both: arms + comparisons

A three-arm trial's *"unenhanced elaboration vs baseline"* and a meta-analysis's
*"spaced online education vs massed online education"* are **the same object** —
a contrast between two named configurations. The synthesis pools that contrast
across studies instead of measuring it once; the trial measures it once. Nothing
about a meta-analysis needed a parallel set of fields. It needed the middle layer
to stop assuming there was exactly one group of people.

**An arm carries no `role`, and no epistemic type.** The first draft gave it one
(`intervention` / `comparator` / `baseline` / `corpus-stratum`) and it was removed
on evidence: nothing read it, and it is not a property of an arm. In the three-arm
fixture, `unenhanced-elaboration` was declared `role: intervention` and is the
**reference** side of `enhanced-vs-unenhanced` — so whether an arm is the
intervention or the comparator **varies by comparison**, which is exactly where
`index_arm` / `reference_arm` already say it. A tag on the arm both duplicates and
contradicts that.

Nor does an arm need a type to mark a synthesis. The containing source already
says `design.family: meta-analysis`, and the arm's own `size: {value: 17, unit:
studies}` already says it is 17 studies rather than 17 people. **An arm is a named
configuration; what it means is read from where it sits.**

What replaced `role` is the invariant it was standing in for without enforcing:
**every arm must be named by at least one comparison.** An arm nothing is
contrasted with cannot be reached from any observation, and is dead data. A
within-subject comparison may name its index arm — "this configuration against its
own earlier state" — which is how a single-group study's one arm gets used.

A single-group study has one arm. An observational survey has `arms: []`. Neither
is a special case; both are the same mechanism with fewer arms.

### Cluster designs: the unit randomised is not the unit analysed

Encoding a four-arm cluster-randomised trial added **four fields and no new
level** — the arms + comparisons abstraction itself did not move.

```yaml
evidence_base:
  unit: participants       # what was ANALYSED — 370 students
  size: {value: 370, unit: participants}
  allocation:              # what was RANDOMISED — 20 classes
    value: 20
    unit: classes
  arms:
    - id: srsd
      allocation: {value: 5, unit: classes}
```

`design.family: cluster-randomized-controlled-trial` **requires**
`evidence_base.allocation`, and an `allocation.unit` equal to `unit` is an
error — if they are the same the design is not clustered. This matters because
every group contrast in the fixture carries **df = 16** (twenty classes minus
four conditions) while 370 students were measured: reading `size` as the
effective sample overstates precision by roughly the design effect.

**`result.clustering`** holds the ICCs and design effects, as a list, each with
its `level` — a three-level model reports more than one, and an unlabelled 0.11
beside an unlabelled 0.49 is unreadable. It is deliberately **not** folded into
`heterogeneity`: I² is between-*study* variation of effects in a synthesis, an
ICC is within-study correlation among observations sharing a cluster, and
pooling the two would be pooling nonsense.

**`result.power`** records power where the source reports it, never computed
here, with `kind` (`a-priori` / `post-hoc` / `sensitivity`) required — the two
are different claims and conflating them flatters an underpowered study. The
fixture's growth-rate null was powered at 0.44, which is the difference between
"no effect" and "no detection".

**`comparisons[].contrast`** carries contrast weights where the contrasts are
not pairwise. Rosário et al. use Helmert contrasts, where H1 sets control
against the *mean of three treatment arms* — the arm lists already carried
which arms are on which side (the same mechanism the heterogeneous comparator
uses), and this carries the weighting as printed.

### Networks: an observation may be about ONE arm

A network meta-analysis broke the one rule that had held through every other
shape: **`comparison_ref` was required on every observation.** A SUCRA is a
ranking of one model within a whole network, resting on no contrast at all, and
forcing it into a synthetic "against everything else" comparison would invent a
comparison the source never made.

```yaml
observations:
  - id: sucra-hybrid-tactical-decision-making
    arm_ref: hybrid-models     # instead of comparison_ref — exactly one
```

**Exactly one of `comparison_ref` or `arm_ref`.** An observation is about a
contrast between configurations *or* about one configuration's standing, never
both and never neither. An arm named only by an `arm_ref` counts as used for the
every-arm-must-be-named invariant.

Three smaller additions came with it:

- **`result.interval_type`** — required wherever `ci_lower`/`ci_upper` are given.
  A frequentist 95% CI and a Bayesian 95% credible interval are different
  objects, and a prediction interval is a third; unlabelled bounds say nothing
  about which.
- **`comparisons[].evidence_route`** — `direct` / `indirect` / `mixed`. In a
  network an estimate for A vs B may rest on **no head-to-head study at all**,
  inferred through the network under transitivity. That is a different kind of
  evidence from a measured contrast.
- **`result.publication_bias`** — `{method, p_value, finding}`, for an
  assessment that was **run and found something**, as distinct from
  `synthesis.attempted_but_precluded`, which records one that could not be run.
  Guo et al. detected bias for skill execution (Egger, p = 0.0077); Martinengo
  et al. attempted the same assessment and were precluded. Two real states.

And one rule of the schema's own turned out to violate the schema's own
principle. `result.k` was **required** on every pooled synthesis effect — until
a network meta-analysis put its per-contrast counts in a figure rather than the
text, leaving only two ways to comply: invent a `k`, or break the schema. Fixed
by **`observability.pooled_k`**: a pooled effect must now say *something* about
k, either the count or an explicit `unreported`. Absent-versus-unreported,
applied to the rule that had forgotten it.

### Single-case designs: the subject needs a name

In a group design the people are a sample and only their **count** matters. In a
multiple-baseline single-case design each participant is a separate replication
of the whole experiment, the findings differ by person, and *"three of the four
participants performed above baseline"* is only meaningful if you can say which
one did not. It was Serena.

```yaml
evidence_base:
  subjects:
    - id: serena
      description: "The one participant whose reading comprehension returned to baseline..."
observations:
  - id: reading-maintenance-serena
    subject_ref: serena
```

`subjects` sits on the evidence base — the people do not vary per observation —
and each observation names the one it is about, symmetric with arms. Absent for
every group design, which is most of the store.

Two more came with it:

- **`tau_u`** in `measure_type`. Single-case designs use non-overlap statistics,
  not standardised mean differences. Its siblings (PND, NAP, IRD) are
  deliberately **not** added until a record needs one.
- **`result.estimate_range`** — `{lower, upper, over}`. Spencer & Kirby report
  *"TauU ES range = 0.64–1.06"* across four participants with **no pooled point
  estimate anywhere**. A range across replications is not an interval around an
  estimate, and without this field the only options were to invent a midpoint or
  drop the effect. `over` is required and is a `{value, unit}` count, because a
  range across participants and a range across outcomes are different claims.
  Carrying both `estimate` and `estimate_range` is an error.

**The phases are the arms.** Baseline, intervention-with-icons and icons-removed
are three named configurations, and a phase change is a `within-subject-baseline`
contrast. Arms + comparisons did not move for this shape either.

### A heterogeneous comparator stays one observation

Either side of a comparison may name **more than one arm**:

```yaml
  - id: spaced-online-vs-heterogeneous-control
    kind: between-groups
    index_arm: spaced-online
    reference_arm:
      - massed-online
      - no-intervention
```

Martinengo et al. pool three studies of which two compared against massed online
education and one against no intervention. The paper reports **one** estimate, so
this is **one** observation — splitting it into per-comparator effects would
invent effects the source never reported. But "the comparator is two
configurations" is relational structure, so it is readable without parsing prose:
the compiler emits `reference_is_heterogeneous: true` alongside the resolved arms.

Per-study contribution counts (2 and 1) are deliberately **not** recorded. The
source does report them, but no use case yet needs that grain, and a field nobody
reads is a field that goes stale.

### Every count carries its unit

The corpus proved this necessary before either fixture was written. Its evidence
entries carry `n=18`, `n=30 studies`, `n=66 articles`, `n=N/A` and
`n=large (aggregated)` — **one field doing four jobs**, so nothing can read it.

Here a count is `{value, unit}` and `unit` is required. 23 studies and 3371
participants are two different facts about one synthesis and both are recorded —
`evidence_base.size` and `evidence_base.additional_sizes`.

### `k` belongs to the observation, not the study

The single clearest reason the middle layer had to stop being one thing.
Martinengo et al. pool **9** studies for knowledge, **3** for clinical behaviour
change and **2** for surgical skills, out of a corpus of **23**. A `k` on the
study would be wrong for every observation in it.

### Reliability, single-group means and structured ages

Added 2026-11-25. The sources the learning-graph simulator cites were checked
against this schema, and three kinds of figure had nowhere to go. Each addition was
tested on a real record before it was added: `van-yperen-2014`, `marsh-2015-study1`
and `gupta-2020`. All three are optional, and the schema stays at version 2.

- **`measure_type: reliability`** records how consistently an instrument, a coding
  scheme or a grader scores. It is a property of a measure, not a relationship
  between configurations.
  - `result.reliability.statistic` says which coefficient.
  - `result.reliability.over` says what it is computed over. An alpha over items
    says nothing about agreement between raters.
  - The variant goes in `form`, in the source's own words ("ICC(2,1), absolute
    agreement").
  - It is not an effect, so it is not one of the measure types that
    `effect_size: unreported` is checked against.

  How the three test records use it:
  - Van Yperen et al. print their coders' agreement as kappa .58 and as 79.5%.
    That is two observations.
  - Marsh et al. give only a range over five scales (".79 < α < .85").
    `estimate_range` holds it without inventing a midpoint.
  - Gupta & Zheng label two raters' agreement "Cronbach's Alpha = 0.969". It is
    recorded as `cronbach_alpha` over `raters`, because that is what the source
    computed.
- **`measure_type: mean`** is one configuration's mean on a stated scale, with its
  SD when printed.
  - The observation must name its group with `arm_ref`, which may now be a list.
    Gupta & Zheng print one mean for higher-prior-knowledge learners with
    completion examples, pooled over the easy and the difficult cells.
  - `result.unit` is required, for the same reason every count carries one.
  - Two means side by side are two observations. A `mean_difference` is recorded
    only where the source reports one.
  - `result.sd` is refused on every other measure type. An SD printed beside a
    contrast belongs in `descriptives`.
- **`population.age`** holds the age figures a source prints (`min`, `max`,
  `mean`, `median`, `sd`), in `years` or `months`. It sits beside the population
  prose, which stays.
  - Marsh et al. print the range, the mean and the SD. Their Study 2 prints only a
    mean.
  - `age: unreported` is the explicit state for a source that prints no age
    figure. Van Yperen et al. code age per sample and test it as a moderator, but
    the article gives no distribution.

The compiled record now carries `configuration.about_arms`: the arms an observation
names with `arm_ref`. Before this, an observation that rests on no contrast (a SUCRA,
and now a mean or a reliability) compiled with nothing saying which configuration it
described. The compiler version is now 5.

**A bound is recorded as a bound** (`result.bound: {operator, value}`, added 2026-11-25 on
the maintainer's go-ahead). Schwartz et al. (2011) say only that coder agreement "was greater
than 98%". Writing 98 as the estimate claims a measured value the source never printed, and
dropping it loses what the source did say. A bound replaces `estimate` and
`estimate_range`, never sits beside them, and a reliability bound must lie in the
statistic's range. A p-value given as "p > .05" stays in `p_value`, which is free text.

**A fitted estimate is recorded when a published paper prints it; one we fitted ourselves
is not** (maintainer, 2026-11-25). Koedinger et al.'s (2023) iAFM estimates of initial
accuracy and gain per practice opportunity are the paper's own published figures, so
`koedinger-2023` records them. A parameter the simulator fitted to a source stays in the
simulator's documentation, which cites the source.

---

## The four epistemic states

Collapsing any pair of these is how a store fills with confident wrong numbers.

| state | written as | means |
|---|---|---|
| not established | field omitted | nobody has looked |
| unreported | `observability.<field>: unreported` | somebody read the source and it does not say |
| **attempted and precluded** | `study.synthesis.attempted_but_precluded` | the authors **tried** the analysis and could not complete it, with the reason |
| measured as null | an observation with a null result | the source looked and found no effect |

Martinengo et al. attempted subgroup analyses and publication-bias assessment and
were precluded by the number of studies and their heterogeneity. Recording that as
`unreported` loses the reason; recording it as absent loses the attempt.

---

## Two more distinctions the schema holds

**A capability is not a valued outcome.** `outcome.role` records which a dependent
variable appears to be; `outcome.role_basis` records whether the source *stated*
that or you *inferred* it; `outcome.source_language` keeps the author's own
construct wording regardless. `outcome.valued_by` is populated **only where the
source identifies who values an outcome** — a researcher measuring graduation does
not establish that anybody values graduation, so the field has no default.

**A research observation is not a design hypothesis.**

```
DESIGN HYPOTHESIS    "Goal A is intended to contribute to Outcome B."
RESEARCH OBSERVATION "Study S observed relationship R between configuration A
                      and Outcome B under population/context C."
```

A finding may later be offered as evidence for or against a logic-model edge, by
something that weighs it. **It does not become that edge here**, and there is no
field in which to write that it does. Every compiled record carries
`kind: research_observation` and `provenance.source_type`.

---

## Derived values: calculated, labelled, never reported

A record may carry figures the source does **not** print, calculated from figures it does
print, in a list of its own beside `observations:` (maintainer, 2026-12-16: "add the
calculations we made to fill in missing data to the wiki and explain that it was
calculated from the reports data"). The learning-graph simulator reads many of its
settings this way: a *d* from two arm means and their SDs, the ratio of two arm means,
the change in an effect between two delays. Recording them here lets anyone check the
arithmetic against the record, and labelling them keeps the protection the rule against
converting at ingestion exists for: a calculated number can never be read as a reported one.

```yaml
derived:                     # optional; beside `observations:`, never inside one
  - id:                      # required; unique among this record's observations and derived values
    metric:                  # required: standardized_mean_difference | ratio | difference |
                             # interval_half_width | any result measure_type but qualitative,
                             # mean and reliability
    value:                   # required, unrounded to six decimals
    source: computed         # required, and `computed` is the only value
    method:                  # required: ratio | share | difference | d_from_means_sd |
                             # d_from_means_se | d_from_means_mse | se_from_ci |
                             # half_width | negate | scale
    parameters: {n: 20}      # d_from_means_se's group size n; scale's factor k
    inputs:                  # required, in the method's order (below)
      - {observation: <id in this record>, field: estimate | sd | standard_error |
         ci_lower | ci_upper | statistic | estimate_range.lower | estimate_range.upper |
         descriptives.adjusted_mean_difference}
    computed_by:             # required: an actor, e.g. claude/unspecified
    note: "Calculated from the data reported in <source>; not reported by the source."
```

| method | inputs, in order | value |
|---|---|---|
| `ratio`, `share` | x, y | x / y |
| `difference` | x, y | x − y |
| `d_from_means_sd` | m_a, sd_a, m_b, sd_b | (m_a − m_b) / √((sd_a² + sd_b²) / 2) |
| `d_from_means_se` | m_a, se_a, m_b, se_b; `parameters.n` | the same, with sd = se·√n |
| `d_from_means_mse` | m_a, m_b, a `statistic` printing one MSE | (m_a − m_b) / √MSE |
| `se_from_ci` | ci_lower, ci_upper | (hi − lo) / (2 × 1.96) |
| `half_width` | ci_lower, ci_upper | (hi − lo) / 2 |
| `negate` | x | −x |
| `scale` | x; `parameters.k` | k·x |

The method names are the simulator's derivation kinds, so a value computed there and the
one recorded here are named alike.

**Why beside the observations and not on one.** A derived value usually reads several
reported results (two arm means, or two means and an ANOVA's MSE), so the lowest level at
which it varies is the record, not any one of the observations it combines.

**What the validator enforces.** `source` must be `computed`; every input must name an
observation in the same record and a field that holds a reported number; and the value is
**recomputed from its inputs** and must equal them, so a derived value cannot drift from
the figures it rests on. No `result` may carry `source`, `computed`, `computed_by`,
`method`, `inputs` or `derived`, and an observation may not carry `derived:`: a result
holds only what the source printed.

**What the compiler does with them.** Each is emitted as its own line of kind
`derived_value`, with `source: computed`, never as a `research_observation`.
`compile_observations.py --explain <key>/<derived-id>` prints one, and `--explain` on an
observation lists every value calculated from it under the heading *CALCULATED FROM THIS
RESULT (not reported by the source)*.

Converting at ingestion stays forbidden: a partial η² in a `result` is never rewritten as a
*d*, and a prediction interval is never computed from a CI into `result.prediction_interval`.

---

## Where the records live

`observations/<study-key>.yaml`, one file per study, keyed by the author-year key
`check_citations.py`, `authorities.ndjson` and `citation_worklist.py` already use.
A study we produced ourselves is keyed the same way and names its release in
`study.release`; two versions of one release that report different estimates are
two files, because an adjusted estimate is a different measurement and
overwriting the first would destroy what was published at the time.

**Not inside a claim's `sources[]` frontmatter**, for three reasons read out of the
code: that block is *derived* (`sync_evidence_codes.py --apply` rebuilds it through
`dump_frontmatter`, which emits only `id/resource/title/author/q/i/n`, and runs
inside the unattended batch chain); `check_source_entry_keys` holds a closed key
set there precisely to catch a rewrite landing on a YAML key; and a study is cited
by many claims, so a per-claim copy is the drift shape this repo has lost weeks to.

**`appears_in` is optional in v2.** v1 required it, which made the evidence layer
depend on the argument layer — a structured record of a real study is valid
evidence whether or not anyone has yet written an argument that appeals to it. The
ratchet stays where it belongs: a *listed* claim and anchor must still resolve, so
a rename fails lint rather than silently orphaning the record.
`check_observations.py --summary` reports records nothing cites.

---

## File shape

```yaml
schema_version: 2

study:                       # the SOURCE
  key:                       # required — equals the filename, lowercase ASCII
  citation:                  # required UNLESS `release:` is given
  release: {ref, version}    # the source is a research RELEASE of ours rather than
                             # a paper we read (research/releases/<ref>/<version>).
                             # It replaces `citation` — a release already carries
                             # title, authors, version and date, and a second copy
                             # here is the drift shape this repo knows well.
                             # Pinned to the version that produced the result and
                             # never moved to a later one.
  doi:                       # string, or null (null is a VERDICT: none registered).
                             # Omitting says only "not established".
  design:
    family:                  # required — closed vocabulary below
    design_detail:           # never infer a stronger design than stated
    preregistration:         # OPTIONAL — {status, registry, id, source_quote}
                             # status: preregistered | not-preregistered | unreported
                             # (unreported = looked, the source does not say;
                             # absent = nobody looked). preregistered requires a
                             # registry or an id: saying where is the claim.
  publication_status:        # OPTIONAL (2026-11-27) — {status, date, notice, note}
                             # status: withdrawn | retracted | expression-of-concern
                             # notice (required): the DOI or URL that states it.
                             # Absent = nothing known against the source. The record
                             # is kept, so a consumer using the figures can find out;
                             # compile emits the field on every row.
  synthesis:                 # REQUIRED iff family is meta-analysis/systematic-review,
                             # and forbidden otherwise
    model:                   # required — e.g. "Random-effects models"
    heterogeneity_statistic: | heterogeneity_thresholds:
    quality_tool: | certainty_framework: | reporting_guideline:
    search: {databases: [...], date_range:, records_screened:, records_included:}
    inclusion: [...] | exclusion: [...] | data_handling: [...]
    attempted_but_precluded:
      - analysis:            # required
        reason:              # required

provenance:                  # required
  source_type:               # research | runtime-learner-data | synthetic-simulation
                             # | llm-proposed | platform-experiment
  extracted_by: | extracted_at: | extraction_method:    # all required.
                             # extraction_method SAYS WHAT WAS READ:
                             # manual-from-publisher-fulltext / -abstract /
                             # manual-from-wiki-claim-page / ingest-pipeline-vNNN (model)
  verification:              # unverified | machine-checked | human-reviewed
  verified_by:               # must be human:<id> if human-reviewed — an agent
                             # must never mark its own extraction reviewed

appears_in:                  # OPTIONAL; each entry validated when present
  - claim:                   # a claims/ slug
    bearing:                 # REQUIRED — supports | contradicts | qualifies.
                             # A property of the EDGE: one result supports one
                             # claim and qualifies another, and the same claim is
                             # supported by one record and contradicted by the
                             # next. Never defaulted — a record read as `supports`
                             # because nobody said otherwise is a fabrication.
    anchor:                  # OPTIONAL — a `### Author Year` heading slug on that
                             # page. Absent means the record names the proposition
                             # WITHOUT having been written into its argument, which
                             # is the normal state for new evidence: promoting it
                             # into `## Evidence` is an editorial act. Ratcheted
                             # when present, so a rename still fails loudly.

evidence_base:               # required — what the results are ABOUT
  unit:                      # required — participants | studies | reports | classes
                             # | schools | sites | effect-sizes | comparisons
                             # | pairs | items | sessions | scales | other
  size: {value, unit}        # required; unit must agree with `unit` above
  additional_sizes:          # every other count worth keeping
    - {value, unit, note}    # note required — say what this counts
  population: | context:     # open-world mappings, as v1
    age: {unit, min, max, mean, median, sd, note}   # OPTIONAL, beside the prose,
                             # never instead of it. unit: years | months.
                             # Only the figures the source prints; at least one
                             # of min/max/mean/median. Or the literal `unreported`
                             # when somebody read the source and it prints none.
  variation:                 # how the base VARIES — a corpus has a distribution
    - {dimension, distribution}   # over populations, not one population
  arms:
    - id:                    # required
      description:           # required. No `role`: an arm's role varies by
                             # comparison, and index_arm/reference_arm carry it.
                             # Every arm must be named by some comparison.
      size: {value, unit}
      elements: [{term, anchors: [...]}]   # `term` required; anchors must resolve
      dose: {amount, unit, detail}
      delivery: {grouping, role, basis}   # OPTIONAL. grouping: individual | pair
                             # | small-group | whole-class | whole-school | self-paced
                             # | mixed | other. role: core-curriculum | supplement
                             # | replacement | add-on | other. basis (REQUIRED):
                             # stated | inferred | ambiguous, as for outcome.role
      implementation_notes: [...]

comparisons:
  - id:                      # required
    kind:                    # required — between-groups | within-subject-baseline
                             # | historical | none | other   ("none" is a VALUE)
    index_arm: | reference_arm:   # an arm id, OR a list of them for a
                                  # heterogeneous side. Required except for kind
                                  # `none` and `within-subject-baseline`, which
                                  # may still name an index arm and usually should
    description:             # required

observations:                # required, non-empty
  - id:                      # required, unique in this file
    sample: {value, unit}    # the analysed n for THIS result
    comparison_ref: | arm_ref:    # EXACTLY ONE. A contrast between
                             # configurations, or one configuration's standing
                             # (a network ranking contrasts nothing)
    analysis_ref:            # an analysis id declared by the release in
                             # `study.release`. Closes the chain claim <- evidence
                             # <- analysis <- dataset <- release <- protocol, so
                             # "why does the wiki believe this" reaches the code
                             # and the data instead of stopping at a citation.
    outcome:
      construct:             # required — your normalised label
      source_language:       # required — the author's own wording, preserved
      measure: | scale:
      direction:             # higher-is-better | lower-is-better | contextual
      role:                  # REQUIRED — capability-evidence | proximal-outcome
                             # | intermediate-outcome | distal-outcome
                             # | organizational-outcome | learner-characteristic
                             # | other
      role_basis:            # required — stated | inferred | ambiguous.
                             # `other` + `ambiguous` is how to DECLINE to
                             # classify; silence is not an option
      valued_by: [{actor, basis}]      # ONLY where the source identifies them
      anchors: [...]
    time:
      label:                 # required
      offset: {value, unit, from}
    result:                  # required
      measure_type:          # required, and the ONLY required field of a result
      estimate: | unit: | ci_lower: | ci_upper: | standard_error: | p_value:
      statistic: | model: | descriptives: | interpretation: | note:
      k: {value, unit}       # REQUIRED for a pooled effect from a synthesis
      heterogeneity: {statistic, value, unit, interpretation}
      prediction_interval: {lower, upper, source}   # `source` required — a PI is
                             # NOT a CI and must never be derived from one
      certainty: {rating, framework}
      # measure_type: qualitative additionally takes finding (required),
      # perspective, collection_method — and MUST NOT carry `estimate`
      # measure_type: reliability REQUIRES reliability: {statistic, over, form}
      #   (statistic and over required) and an estimate or estimate_range;
      #   kappas, alphas and ICCs lie in -1..1, percent_agreement in 0..100
      # measure_type: mean REQUIRES estimate and unit, takes sd, and the
      #   observation must name its group with arm_ref (one arm or a list)
      bound: {operator, value}   # OPTIONAL, INSTEAD of estimate: a value the source
                             # prints only as a limit (">98%"). operator: < <= > >=
    moderators:
      reported: [{variable, relationship, source_quote}]   # all three required
      candidate: [...]       # plausible explanations; never promoted
    observability:           # required — all four
      population_detail: | implementation_detail: | outcome_timing: | effect_size:
                             # observed | partial | unreported
    observability_notes:
    impact_context:          # OPTIONAL — what a standardized effect needs, beyond the
                             # record, before an external benchmark (Kraft 2020) may
                             # read it. Holds ONLY what the record lacks; assignment,
                             # metric, value, interval, horizon, comparator and
                             # objective are derived by scripts/impact_benchmarks.py.
      verified_against_source:   # REQUIRED true|false — checked against the source?
      population_band:       # required — pre-k-12 | postsecondary | adult-workplace
                             # | mixed | unknown
      outcome_class:         # required — standardized-achievement | researcher-designed
                             # | course-assessment | self-report | behavioural | other | unknown
      unit:                  # required — single-study | homogeneous-synthesis
                             # | heterogeneous-synthesis | unknown
      assignment:            # only when the design family does not settle it:
                             # randomized | credible-quasi-experiment
                             # | weak-quasi-experiment | non-experimental | unknown
      learner_start: | measure_alignment: | score_range: | standardization_denominator:
                             # all required, free text; "unknown" is a legal answer
    source_quote:            # required
    source_location:

derived: [...]               # values CALCULATED from the results above, labelled
                             # source: computed (see "Derived values")

not_yet_extracted: [...]     # findings seen and not encoded. An observation with
                             # no result is not a null, it is an unwritten record
```

### Closed vocabularies

| field | values |
|---|---|
| `study.design.family` | `randomized-controlled-trial` `cluster-randomized-controlled-trial` `quasi-experimental` `observational` `longitudinal` `qualitative` `mixed-methods` `meta-analysis` `systematic-review` `simulation` `other` |
| `result.measure_type` | `tau_u` `cohens_d` `hedges_g` `odds_ratio` `risk_ratio` `correlation` `mean_difference` `standardized_mean_difference` `regression_coefficient` `probability` `count` `qualitative` `eta_squared` `partial_eta_squared` `reliability` `mean` `other` |
| `result.reliability.statistic` | `icc` `cohens_kappa` `weighted_kappa` `fleiss_kappa` `kr20` `cronbach_alpha` `percent_agreement` `other` |
| `result.reliability.over` | `raters` `items` `occasions` `forms` `other` |
| `population.age.unit` | `years` `months` |
| `result.bound.operator` | `<` `<=` `>` `>=` |
| count `unit` | `participants` `studies` `reports` `classes` `schools` `sites` `effect-sizes` `comparisons` `pairs` `items` `sessions` `scales` `other` |
| `comparisons[].kind` | `between-groups` `within-subject-baseline` `historical` `none` `other` |
| `observability.*` | `observed` `partial` `unreported` |
| `heterogeneity.statistic` | `I2` `tau2` `Q` `H` `other` |

`eta_squared` / `partial_eta_squared` are additions to the commissioned list: partial
η² is the effect size an ANOVA prints, and `other` is where a value stops being
comparable with anything.

Everything else — population, context, arm descriptions, all prose — is deliberately
**open-world**. A closed demographic ontology would force "newly arrived migrant
students aged 11–19 across nine north-east Italian secondary schools" into a box that
loses the study.

---

## Wiki concepts are anchors, not a target ontology

`arms[].elements[].anchors` and `outcome.anchors` link to existing pages by
bundle-relative path without the `.md`. Every anchor must resolve on disk.

**`term` and `source_language` are never replaced by an anchor.** The goal is
`human concept anchors + raw source-described variables`, not conformity: a study
whose active ingredient has no wiki page is fully representable, and does not
justify inventing a page for it.

---

## Tools

```bash
python3 scripts/check_observations.py            # validate; exit 1 on any problem
python3 scripts/check_observations.py --summary  # what is in the store, and orphans
python3 scripts/check_observations.py --stub <claim-slug>
python3 scripts/lint.py --type observations      # the same checks, in CI
python3 scripts/compile_observations.py          # research_observation NDJSON
python3 scripts/compile_observations.py --explain <study-key>/<observation-id>
python3 scripts/compile_observations.py --explain <study-key>/<derived-id>   # a calculated value
```

`--explain` is the acceptance test run as a command: *what exactly was done, to whom,
compared with what, in what context, measured how, at what time, with what result and
uncertainty, and what important information was not reported* — from the record alone,
reading no narrative prose.

## What the compiler will not do

- **No metric conversion.** A partial η² stays a partial η²; an SMD stays an SMD.
  Turning β = 17.17 words into a *d* needs a pooled SD nobody printed. A value the record
  carries in `derived:` is emitted as a separate `derived_value` line marked
  `source: computed`; the compiler itself calculates nothing.
- **No pooling, no averaging, no universal weights.** Two observations of one
  intervention are two rows and stay two rows.
- **No derived prediction intervals.** A CI is about the mean effect and a PI about
  the next study; `prediction_interval.source` is required so a computed one can
  never be read as a reported one.
- **No design-model edges**, and **no filling of gaps** — `observability` rides on
  every emitted record.
