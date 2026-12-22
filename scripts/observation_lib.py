#!/usr/bin/env python3
"""
observation_lib.py — the structured record of what a study actually did.

A claim page argues something; an observation file records the configuration
that argument rests on. `d = .78` is not a weight between two concepts, it is
one measurement of one configuration on one population against one comparison
at one point in time.

THREE LEVELS, NOT TWO (schema_version 2)
----------------------------------------
v1 had two: a `study` whose population/context/intervention were assumed
SINGULAR, and the observations under it. That middle assumption is a
primary-study assumption, and it broke the moment a meta-analysis and a
three-arm trial were put through it. So the levels are now:

  study          the SOURCE. What the report is, and by what method it produced
                 results. `synthesis:` appears iff it pools other people's work.
  evidence_base  what the results are ABOUT: who or what was counted, in what
                 population and context, and the ARMS the source contrasts.
  observations   the individual results, each naming one comparison of arms,
                 at one time, on one outcome, with its own analysed sample.

The generalisation that makes one schema fit both shapes is **arms +
comparisons**. A three-arm trial's "unenhanced elaboration vs baseline" and a
meta-analysis's "spaced online education vs massed online education" are the
same object — a contrast between two named configurations. The synthesis just
pools that contrast across studies instead of measuring it once. Nothing about
a meta-analysis needed a parallel set of fields; it needed the middle layer to
stop assuming there was exactly one group of people.

THE GOVERNING RULE
------------------
Put information at the LOWEST LEVEL AT WHICH IT ACTUALLY VARIES, and preserve
observations at the GRAIN AT WHICH THE SOURCE ACTUALLY REPORTS THEM.

That one rule explains every placement here, and it is also what settled the
two questions this schema got wrong first time round:

  * total corpus N varies per study, so it sits on `evidence_base`; analysed N
    varies per result, so it sits on the observation;
  * `k` varies per pooled estimate (9 for knowledge, 2 for surgical skills,
    from one corpus of 23), so it sits on the result;
  * arms and comparisons vary per contrast rather than per result or per
    study, so they sit between the two;
  * an arm has no fixed `role`, because whether it is the intervention or the
    comparator varies BY COMPARISON — see `comparisons` below;
  * and a pooled estimate over heterogeneous comparators stays ONE
    observation, because that is the grain the source reports, with the
    heterogeneity recorded structurally rather than normalised into effects
    nobody measured.

EVERY COUNT CARRIES ITS UNIT
----------------------------
The corpus had already proved this necessary before either fixture was
written. Its evidence entries carry `n=18`, `n=30 studies`, `n=66 articles`,
`n=N/A` and `n=large (aggregated)` — one field doing four jobs, so nothing can
read it. Here a count is `{value, unit}` and `unit` is required: 23 studies and
3371 participants are two different facts about one synthesis, and both are
recorded.

WHY NOT IN THE CLAIM'S FRONTMATTER
----------------------------------
`sources[]` is DERIVED: `sync_evidence_codes.py --apply` rebuilds it from the
body's `## Evidence` through `okf_lib.dump_frontmatter`, which emits exactly
id/resource/title/author/q/i/n — so anything nested there dies on the next run
of a script already in the unattended batch chain. `check_source_entry_keys`
also holds a closed key set there on purpose. And a study is cited by many
claims, so a per-claim copy is the drift shape this repo has lost weeks to.

ABSENCE IS NOT A VERDICT
------------------------
An omitted field means "not established". `observability.<field>: unreported`
means "somebody read the source and it does not say". And
`study.synthesis.attempted_but_precluded` means a third thing again — the
authors TRIED an analysis and could not complete it, which is a finding about
the evidence base rather than a silence. Martinengo et al. attempted subgroup
analyses and publication-bias assessment and were precluded by both the number
of studies and their heterogeneity; recording that as `unreported` would lose
the reason and recording it as absent would lose the attempt.

A RESEARCH OBSERVATION IS NOT A DESIGN HYPOTHESIS
-------------------------------------------------
There is deliberately NO field saying "this supports design edge X". A design
logic model says "Goal A is intended to contribute to Outcome B"; a record here
says "Study S observed relationship R between configuration A and outcome B
under population/context C". The second may later be offered as evidence for or
against the first, by something that weighs it. It does not become it here.
"""

from __future__ import annotations

import os
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - environment problem, not data
    print("observation_lib needs PyYAML (pip install -r requirements-docs.txt)",
          file=sys.stderr)
    raise

WIKI_ROOT = Path(__file__).parent.parent
OBS_DIR = WIKI_ROOT / "observations"

SCHEMA_VERSION = 2

# ---------------------------------------------------------------- vocabularies
#
# Closed where a wrong value silently mis-weights a study; open (free text)
# wherever the author's own language carries information a category would throw
# away. Population, context, arm descriptions and all prose stay open ON
# PURPOSE — a closed demographic ontology would force "newly arrived migrant
# students aged 11-19 across nine north-east Italian secondary schools" into a
# box that loses the study.

DESIGN_FAMILIES = {
    "randomized-controlled-trial",
    # Named separately because the unit randomised is not the unit analysed,
    # and that changes what every estimate in the study means. Requires
    # `evidence_base.allocation` — see CLUSTER_ALLOCATION below.
    "cluster-randomized-controlled-trial",
    "quasi-experimental", "observational",
    "longitudinal", "qualitative", "mixed-methods", "meta-analysis",
    "systematic-review", "simulation", "other",
}

# Families whose results are ABOUT other studies rather than about people the
# authors measured. These require `study.synthesis` and an evidence_base
# counted in studies.
SYNTHESIS_FAMILIES = {"meta-analysis", "systematic-review"}

MEASURE_TYPES = {
    "cohens_d", "hedges_g", "odds_ratio", "risk_ratio", "correlation",
    "mean_difference", "standardized_mean_difference", "regression_coefficient",
    "probability", "count", "qualitative", "other",
    # Beyond the commissioning list: partial eta squared is the effect size an
    # ANOVA actually prints, and `other` is where a value stops being
    # comparable with anything.
    "eta_squared", "partial_eta_squared",
    # Single-case designs use non-overlap statistics, not standardised mean
    # differences. Tau-U is the one the first SCED fixture reports; its
    # siblings (PND, NAP, IRD) are deliberately NOT added until a record needs
    # one, because a vocabulary value nobody uses goes stale.
    "tau_u",
    # A property of a MEASURE, not a relationship between configurations: how
    # consistently an instrument, a coding scheme or a grader scores. Every
    # grading source the simulator cites reports one, and before this value
    # they were written into `other` or into prose (`model:`), where nothing
    # could find them. Requires `result.reliability` naming the statistic and
    # what it is computed over — see RELIABILITY_STATISTICS.
    "reliability",
    # One configuration's mean on a stated scale, with its SD when printed. A
    # mean is a description of a group, never an effect, so it must name the
    # arm it describes (`arm_ref`) and the unit it is in (`result.unit`). Two
    # means side by side are two observations; the difference between them is
    # a `mean_difference` only where the source reports one.
    "mean",
}

# The subset that quantifies a RELATIONSHIP rather than describing a sample.
# A SILL mean of 3.09 beside `effect_size: unreported` is two true statements;
# an odds ratio beside it is a contradiction.
EFFECT_MEASURE_TYPES = {
    "cohens_d", "hedges_g", "odds_ratio", "risk_ratio", "correlation",
    "mean_difference", "standardized_mean_difference", "regression_coefficient",
    "eta_squared", "partial_eta_squared",
}

# What a count counts. Required on every {value, unit} pair, because the wiki's
# own `n=` field already proved that a bare number is unreadable.
COUNT_UNITS = {
    "participants", "studies", "reports", "classes", "schools", "sites",
    "effect-sizes", "comparisons", "pairs", "items", "sessions", "other",
    # Measurement scales, for a figure reported across them: Marsh et al. (2015)
    # give one alpha range over five self-concept scales.
    "scales",
}

# Which reliability or agreement coefficient a `reliability` result is. Only the
# ones a record or a simulator source needs: ICC, kappa, KR-20 and alpha were
# named by the grading sources, percent agreement by van Yperen et al. (2014),
# who print it beside their kappa. Siblings (omega, Krippendorff's alpha,
# split-half) are added when a record needs one, not before.
RELIABILITY_STATISTICS = {
    "icc", "cohens_kappa", "weighted_kappa", "fleiss_kappa", "kr20",
    "cronbach_alpha", "percent_agreement", "other",
}

# What the coefficient is computed OVER — the facet whose consistency it
# measures. An alpha of .85 over items says nothing about agreement between
# raters, and a kappa between two coders says nothing about the items; a bare
# "reliability .85" cannot be read without this.
RELIABILITY_FACETS = {"raters", "items", "occasions", "forms", "other"}

# A structured age is optional and sits BESIDE the population prose, never in
# place of it: "Grades 7 and 10" or "first-semester engineering students"
# carries what the numbers cannot.
AGE_UNITS = {"years", "months"}

# A value a source reports only as a limit: "agreement was greater than 98%",
# "all ps > .10". Recording the limit as the estimate would claim a measured
# value the source never printed; dropping it loses what the source did say.
BOUND_OPERATORS = {"<", "<=", ">", ">="}

DIRECTIONS = {"higher-is-better", "lower-is-better", "contextual"}

# The Learning Design Spec separates a learner capability from a valued
# outcome. A dependent variable is not automatically a competency —
# "training completion -> workplace performance" measures neither end as one.
OUTCOME_ROLES = {
    "capability-evidence", "proximal-outcome", "intermediate-outcome",
    "distal-outcome", "organizational-outcome", "learner-characteristic",
    "other",
}
ROLE_BASIS = {"stated", "inferred", "ambiguous"}

# HOW an arm was delivered, which "Four Gaps in the Learning Graph" found
# explains about 2% of the variation in effect across 1,389 randomised studies:
# real, small, and only measurable if somebody records it. Two separate axes,
# because "small group" and "supplement" answer different questions — who is
# taught together, and what the arm replaces or adds to. `basis` is required
# for the same reason outcome.role_basis is: an extractor can usually infer a
# grouping, and an inferred one must never read as a stated one.
DELIVERY_GROUPING = {"individual", "pair", "small-group", "whole-class", "whole-school",
                     "self-paced", "mixed", "other"}
DELIVERY_ROLE = {"core-curriculum", "supplement", "replacement", "add-on", "other"}

# Whether the study was pre-registered. Selection-free trial corpora put
# effects several times smaller than published single studies, and
# pre-registration is the one design fact that lets a later reader correct for
# that — so it is recorded where the source states it. `unreported` means
# someone looked and the source does not say; absent means nobody looked. A
# `preregistered` status must name where, or it is an assertion with nothing
# behind it.
PREREGISTRATION_STATUS = {"preregistered", "not-preregistered", "unreported"}

# A source's standing after publication (added 2026-11-27, when a simulator
# source turned out to be a withdrawn preprint). Absent means nothing is known
# against it, as for every record written before the field existed. A record of
# a withdrawn or retracted source is kept, because a consumer that already uses
# its figures must be able to find out; the field is what stops it reading as
# sound. `notice` names where the withdrawal is stated (a DOI or URL).
PUBLICATION_STATUS = {"withdrawn", "retracted", "expression-of-concern"}

# Recorded ONLY where the source identifies them. A researcher measuring
# graduation does not establish that anybody values graduation, so this field
# has no default.
ACTORS = {"learner", "teacher", "institution", "employer", "community",
          "government", "researcher", "other"}

OBSERVABILITY_STATES = {"observed", "partial", "unreported"}

SOURCE_TYPES = {"research", "runtime-learner-data", "synthetic-simulation",
                "llm-proposed", "platform-experiment"}
VERIFICATION_STATES = {"unverified", "machine-checked", "human-reviewed"}

# An arm carries NO `role`. It was there in the first draft and removed on
# evidence: nothing read it, and it is not a property of an arm. In the
# three-arm fixture `unenhanced-elaboration` was declared `role: intervention`
# and is the REFERENCE side of `enhanced-vs-unenhanced` — so whether an arm is
# the intervention or the comparator varies by comparison, which is exactly
# where `index_arm`/`reference_arm` already say it. A type tag on the arm
# duplicates that and contradicts it.
#
# Nor does an arm need an epistemic type to mark a synthesis: the containing
# source already says `design.family: meta-analysis`, and the arm's own
# `size: {value: 17, unit: studies}` already says it is 17 studies rather than
# 17 people. An arm is a named configuration; what it means is read from where
# it sits.

COMPARISON_KINDS = {
    "between-groups",          # separate people, or separate corpus strata
    "within-subject-baseline", # the same people, earlier
    "historical",
    "none",                    # explicitly no counterfactual — recorded, never omitted
    "other",
}

TIME_UNITS = {"minutes", "hours", "days", "weeks", "months", "years",
              "sessions", "items", "readings"}

HETEROGENEITY_STATISTICS = {"I2", "tau2", "Q", "H", "other"}

# Deliberately NOT folded into `heterogeneity`. Both answer "how much does this
# vary across the units it pools over", and they are different questions: I2 is
# between-STUDY heterogeneity of effects in a synthesis; an ICC is the
# within-study correlation of observations sharing a cluster. Merging them
# would be exactly the normalise-into-one-shape error this schema exists to
# avoid, and a consumer pooling an ICC with an I2 would be pooling nonsense.
CLUSTERING_STATISTICS = {"ICC", "design-effect", "other"}

# Power is recorded where it is reported and never computed here. Rosario et
# al. report a POST-HOC power of 0.44 for their group-by-time interaction —
# which is a fact about that one test, not about the study, so it rides on the
# result. `kind` is required because a-priori and post-hoc power are different
# claims and conflating them flatters an underpowered study.
POWER_KINDS = {"a-priori", "post-hoc", "sensitivity"}

# An interval is not just two numbers. A frequentist 95% CI and a Bayesian 95%
# credible interval are different objects with different interpretations, and
# a prediction interval is a third thing again. Required wherever ci_lower and
# ci_upper are given, so nothing downstream has to guess which it holds.
INTERVAL_TYPES = {"confidence", "credible", "prediction", "other"}

# In a network meta-analysis an estimate for A vs B may rest on no head-to-head
# study at all — it is inferred through the network under the transitivity
# assumption. That is a different kind of evidence from a measured contrast and
# a consumer weighting rows needs to be able to tell.
EVIDENCE_ROUTES = {"direct", "indirect", "mixed"}

# What a record SAYS about a claim it is listed against. The direction is a
# property of the (evidence, claim) EDGE, not of either end: one study's result
# supports one claim and qualifies another, and the same claim is supported by
# one record and contradicted by the next. That is why it sits here rather than
# on the claim page — and why it is required, not defaulted. A record silently
# read as `supports` because nobody said otherwise is the shape of error this
# repo has spent weeks on elsewhere.
BEARINGS = {"supports", "contradicts", "qualifies"}

KEY_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


# ------------------------------------------------------------- derived values
#
# A figure the source does not print, CALCULATED from figures it does print:
# a d from two arm means and their SDs, the ratio of two arm means, the change
# in an effect between two delays. Converting a metric during ingestion stays
# forbidden (a partial eta squared is never rewritten as a d in `result`), but a
# calculated value is allowed in the record's own `derived:` list, labelled as
# calculated, with its method and its inputs (maintainer, 2026-12-16: "add the
# calculations we made to fill in missing data to the wiki and explain that it
# was calculated from the reports data").
#
# Why a list beside `observations:` and not a field on one observation: a
# derived value usually combines several reported results (two arm means, a
# mean and an ANOVA's MSE), so the lowest level at which it varies is the
# record, not any one of the observations it reads. Each input names the
# observation and the field it reads, and the validator RECOMPUTES the value
# from them: a derived value that does not follow from the record fails, so it
# can never drift from the figures it rests on.
#
# The method names are the learning-graph simulator's derivation kinds
# (LearnerSim's tools/check_wiki_refs.py), so a value computed there and the
# value recorded here are named the same way. Each method takes its inputs in a
# fixed order:
#   ratio, share       [x, y]                    x / y
#   difference         [x, y]                    x - y
#   d_from_means_sd    [m_a, sd_a, m_b, sd_b]    (m_a - m_b) / sqrt((sd_a^2 + sd_b^2) / 2)
#   d_from_means_se    [m_a, se_a, m_b, se_b]    the same with sd = se * sqrt(n); parameters: {n}
#   d_from_means_mse   [m_a, m_b, statistic]     (m_a - m_b) / sqrt(MSE), the MSE read from the
#                                                printed statistic ("MSE = 0.025")
#   se_from_ci         [ci_lower, ci_upper]      (hi - lo) / (2 * 1.96)
#   half_width         [ci_lower, ci_upper]      (hi - lo) / 2
#   negate             [x]                       -x
#   scale              [x]                       k * x; parameters: {k}
DERIVED_METHODS = {
    "ratio": 2, "share": 2, "difference": 2,
    "d_from_means_sd": 4, "d_from_means_se": 4, "d_from_means_mse": 3,
    "se_from_ci": 2, "half_width": 2, "negate": 1, "scale": 1,
}
# The metric a derived value is: the result vocabulary where it fits, plus the
# three shapes a calculation produces that no source result is.
DERIVED_METRICS = (MEASURE_TYPES - {"qualitative", "mean", "reliability"}) | {
    "ratio", "difference", "interval_half_width"}
# Fields an input may read from a reported result. `statistic` is text, read
# only by d_from_means_mse for its MSE.
DERIVED_INPUT_FIELDS = {"estimate", "sd", "standard_error", "ci_lower", "ci_upper",
                        "statistic", "estimate_range.lower", "estimate_range.upper",
                        "descriptives.adjusted_mean_difference"}
DERIVED_NOTE_RE = re.compile(r"^Calculated from the data reported in .+; not reported by the source\.$")
# Keys that mark a value as calculated. None may appear inside an observation's
# `result`, which holds only what the source printed.
COMPUTED_MARKERS = {"derived", "computed_by", "computed", "method", "inputs", "source"}
_MSE_RE = re.compile(r"\bMS[Ee]\s*=\s*([0-9][0-9,]*\.?[0-9]*)")


def _input_value(res: dict, field: str):
    if "." in field:
        a, b = field.split(".", 1)
        return (res.get(a) or {}).get(b) if isinstance(res.get(a), dict) else None
    return res.get(field)


def compute_derived(method: str, values: list, parameters: dict | None = None) -> float:
    """The value `method` gives on `values` (in the order DERIVED_METHODS documents).
    Raises ValueError when it cannot be computed."""
    p = parameters or {}
    v = values
    if method in ("ratio", "share"):
        if not v[1]:
            raise ValueError("the denominator is zero")
        return v[0] / v[1]
    if method == "difference":
        return v[0] - v[1]
    if method == "d_from_means_sd":
        return (v[0] - v[2]) / ((v[1] ** 2 + v[3] ** 2) / 2) ** 0.5
    if method == "d_from_means_se":
        n = p.get("n")
        if not isinstance(n, int) or isinstance(n, bool) or n < 1:
            raise ValueError("d_from_means_se needs parameters.n, the group size, as a positive integer")
        return (v[0] - v[2]) / ((v[1] ** 2 * n + v[3] ** 2 * n) / 2) ** 0.5
    if method == "d_from_means_mse":
        found = _MSE_RE.findall(str(v[2] or ""))
        if len(found) != 1:
            raise ValueError("the third input's statistic does not print exactly one MSE")
        return (v[0] - v[1]) / float(found[0].replace(",", "")) ** 0.5
    if method == "se_from_ci":
        return (v[1] - v[0]) / (2 * 1.96)
    if method == "half_width":
        return (v[1] - v[0]) / 2
    if method == "negate":
        return -v[0]
    if method == "scale":
        k = p.get("k")
        if isinstance(k, bool) or not isinstance(k, (int, float)):
            raise ValueError("scale needs parameters.k, a number")
        return k * v[0]
    raise ValueError(f"unknown method {method!r}")


def _validate_derived(rec, key, issues, results_by_id) -> None:
    """The record's `derived:` list: calculated values, never read as reported."""
    der = rec.get("derived")
    if der is None:
        return
    if not isinstance(der, list) or not der:
        _err(issues, key, "derived: must be a non-empty list when present")
        return
    seen: set = set()
    for j, d in enumerate(der):
        where = f"{key}.derived[{j}]"
        if not isinstance(d, dict):
            _err(issues, where, "must be a mapping")
            continue
        did = d.get("id")
        _str(issues, where, did, "id", required=True)
        if did:
            where = f"{key}.derived/{did}"
            if did in seen or did in results_by_id:
                _err(issues, where, "id is not unique among this record's observations and derived values")
            seen.add(did)
        # `computed` is the only value, and it is required: a derived value can
        # never be marked reported, and a missing marker is not allowed to mean one.
        if d.get("source") != "computed":
            _err(issues, where, f"source must be `computed` (got {d.get('source')!r}); a value the "
                                "source prints belongs in an observation's result")
        _enum(issues, where, d.get("metric"), DERIVED_METRICS, "metric", required=True)
        method = d.get("method")
        _enum(issues, where, method, set(DERIVED_METHODS), "method", required=True)
        _str(issues, where, d.get("computed_by"), "computed_by", required=True)
        note = d.get("note")
        _str(issues, where, note, "note", required=True)
        if isinstance(note, str) and not DERIVED_NOTE_RE.match(note.strip()):
            _err(issues, where, "note must read 'Calculated from the data reported in <source>; not "
                                "reported by the source.'")
        val = d.get("value")
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            _err(issues, where, f"value must be a number (got {val!r})")
            val = None
        params = d.get("parameters")
        if params is not None and not isinstance(params, dict):
            _err(issues, where, "parameters must be a mapping")
            params = None
        inputs = d.get("inputs")
        if not isinstance(inputs, list) or not inputs:
            _err(issues, where, "inputs: a list of {observation, field} is required")
            continue
        values, ok = [], True
        for i, inp in enumerate(inputs):
            w = f"{where}.inputs[{i}]"
            if not isinstance(inp, dict):
                _err(issues, w, "must be a mapping {observation, field}")
                ok = False
                continue
            oid, fld = inp.get("observation"), inp.get("field")
            if oid not in results_by_id:
                _err(issues, w, f"observation {oid!r} is not an observation in this record")
                ok = False
                continue
            if fld not in DERIVED_INPUT_FIELDS:
                _err(issues, w, f"field {fld!r} is not one of {sorted(DERIVED_INPUT_FIELDS)}")
                ok = False
                continue
            x = _input_value(results_by_id[oid], fld)
            if x is None or (fld != "statistic" and (isinstance(x, bool) or not isinstance(x, (int, float)))):
                _err(issues, w, f"{oid}.result.{fld} is not a reported number")
                ok = False
                continue
            values.append(x)
        if not ok or method not in DERIVED_METHODS:
            continue
        if len(values) != DERIVED_METHODS[method]:
            _err(issues, where, f"{method} takes {DERIVED_METHODS[method]} inputs, not {len(values)}")
            continue
        try:
            want = compute_derived(method, values, params)
        except (ValueError, TypeError, ZeroDivisionError) as e:
            _err(issues, where, f"cannot be recomputed from its inputs: {e}")
            continue
        # The stored value is the unrounded result to six decimals; it must be
        # what the inputs give, so the record cannot drift from its own figures.
        if val is not None and abs(val - want) > 5e-7 * max(1.0, abs(want)):
            _err(issues, where, f"value {val} does not follow from its inputs ({method} gives {want:.6f})")


# ------------------------------------------------------------------- helpers

def _err(issues: list, where: str, msg: str) -> None:
    issues.append(f"{where}: {msg}")


def _enum(issues, where, value, allowed, field, required=False):
    if value is None:
        if required:
            _err(issues, where, f"{field} is required")
        return
    if value not in allowed:
        _err(issues, where, f"{field} is {value!r}; expected one of {', '.join(sorted(allowed))}")


def _str(issues, where, value, field, required=False):
    if value is None or value == "":
        if required:
            _err(issues, where, f"{field} is required")
        return
    if not isinstance(value, str):
        _err(issues, where, f"{field} must be a string, got {type(value).__name__}")


def _count(issues, where, value, field, required=False):
    """A {value, unit} pair. The unit is not optional: the wiki's own `n=`
    field already demonstrated what a bare number costs — `n=30 studies`,
    `n=66 articles` and `n=18` sit in one column and nothing can read it."""
    if value is None:
        if required:
            _err(issues, where, f"{field} is required")
        return
    if not isinstance(value, dict):
        _err(issues, where, f"{field} must be a mapping {{value, unit}}")
        return
    if not isinstance(value.get("value"), (int, float)):
        _err(issues, where, f"{field}.value must be a number")
    _enum(issues, where, value.get("unit"), COUNT_UNITS, f"{field}.unit", required=True)


def _validate_age(issues, where, age) -> None:
    """`population.age`: a mapping of numbers in a stated unit, or the literal
    `unreported`.

    Absent means nobody looked; `unreported` means somebody read the source and
    it prints no age figure (van Yperen et al. 2014 code age per sample and print
    no distribution of it). Only the numbers the source prints are given — a
    range with no mean stays a range, and a mean is never computed from one."""
    if age == "unreported":
        return
    if not isinstance(age, dict):
        _err(issues, where, "age must be a mapping {unit, min, max, mean, sd} or the "
                            f"literal 'unreported' (got {age!r})")
        return
    _enum(issues, where, age.get("unit"), AGE_UNITS, "age.unit", required=True)
    nums = {}
    for f in ("min", "max", "mean", "median", "sd"):
        v = age.get(f)
        if v is None:
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            _err(issues, where, f"age.{f} must be a number (got {v!r})")
        else:
            nums[f] = v
    if not ({"min", "max", "mean", "median"} & set(nums)):
        _err(issues, where, "age carries no figure — give at least one of min, max, mean "
                            "or median, or write `age: unreported`")
    if "sd" in nums and "mean" not in nums:
        _err(issues, where, "age.sd without age.mean describes nothing")
    if nums.get("sd", 0) < 0:
        _err(issues, where, "age.sd must not be negative")
    lo, hi = nums.get("min"), nums.get("max")
    if lo is not None and hi is not None and lo > hi:
        _err(issues, where, f"age.min {lo} is above age.max {hi}")
    for f in ("mean", "median"):
        v = nums.get(f)
        if v is not None and ((lo is not None and v < lo) or (hi is not None and v > hi)):
            _err(issues, where, f"age.{f} {v} lies outside age.min..age.max")
    unknown = set(age) - {"unit", "min", "max", "mean", "median", "sd", "note"}
    if unknown:
        _err(issues, where, f"age has unknown field(s) {sorted(unknown)}; allowed: unit, "
                            "min, max, mean, median, sd, note")
    if age.get("note") is not None:
        _str(issues, where, age.get("note"), "age.note")


def arms_named(value) -> list:
    """An arm reference is a string or a list of strings, always read as a list.

    Authored either way for ergonomics — one arm is the overwhelmingly common
    case and should not need brackets — and normalised here so that every
    consumer sees one shape. Same call the repo makes about unescaping
    Crossref's HTML entities once, at the boundary."""
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [v for v in value if isinstance(v, str)]
    return []


def _anchors(anchors, issues, where):
    """Wiki concept anchors are bundle-relative page paths without the .md.

    Source language is preserved alongside them and never replaced by them:
    the point is `human concept anchors + raw source-described variables`, not
    ontology conformity. An anchor nobody can follow is worse than none."""
    for a in anchors or []:
        if not isinstance(a, str):
            _err(issues, where, f"anchor {a!r} must be a string like 'principles/game-based-learning'")
        elif not (WIKI_ROOT / f"{a}.md").is_file():
            _err(issues, where, f"anchor {a!r} does not resolve to a page on disk")


def _elements(elements, issues, where):
    for i, el in enumerate(elements or []):
        w = f"{where}.elements[{i}]"
        if not isinstance(el, dict):
            _err(issues, w, "must be a mapping with at least `term`")
            continue
        _str(issues, w, el.get("term"), "term", required=True)
        _anchors(el.get("anchors"), issues, w)


# -------------------------------------------------------------- the validator

# `--stub` has always promised that "the validator refuses the file until the
# TODOs are gone", and that was only ever two-thirds true. A TODO landing in an
# enum (`family: TODO`) or a date field fails on its own shape — but a TODO in a
# free-text field validated clean, verified by injecting one into
# `outcome.source_language` and watching the whole store report 0 issues.
#
# Free text is where a stub puts most of its TODOs, and on a study plan it is
# where `disconfirming_result` lives — the one field prespecification rests on.
# A skeleton that can be committed with its prediction still reading TODO is
# worse than no skeleton, because it looks registered.
#
# Scanned over the raw file text rather than the parsed record: a TODO in a key,
# a comment or a nested structure nothing else reads is the same unfinished
# file, and parsing to find it would mean walking every container by hand.
TODO_RE = re.compile(r"\bTODO\b")


def find_todos(text: str, where: str) -> list:
    """Unfilled stub markers, as (line number, line) — one issue per file."""
    hits = [(i, ln.strip()) for i, ln in enumerate(text.splitlines(), 1)
            if TODO_RE.search(ln)]
    if not hits:
        return []
    shown = "; ".join(f"line {i}: {ln[:60]}" for i, ln in hits[:3])
    more = f" (+{len(hits) - 3} more)" if len(hits) > 3 else ""
    return [f"{where}: {len(hits)} unfilled TODO marker(s) — {shown}{more}. "
            f"A stub is not a record until every one is answered from the source"]


def validate_record(rec: dict, key: str, claim_index: dict | None = None) -> list:
    """Return a list of human-readable problems. Empty list means valid."""
    issues: list = []
    if not isinstance(rec, dict):
        return [f"{key}: file does not contain a YAML mapping"]

    if rec.get("schema_version") != SCHEMA_VERSION:
        _err(issues, key, f"schema_version is {rec.get('schema_version')!r}; "
                          f"this reader understands {SCHEMA_VERSION}")

    family = _validate_study(rec, key, issues)
    _validate_provenance(rec, key, issues)
    _validate_appears_in(rec, key, issues, claim_index)
    arm_ids, subject_ids = _validate_evidence_base(rec, key, issues, family)
    comp_ids = _validate_comparisons(rec, key, issues, arm_ids)

    obs = rec.get("observations")
    if not isinstance(obs, list) or not obs:
        _err(issues, key, "observations: at least one is required")
        obs = []
    seen: set = set()
    for i, o in enumerate(obs):
        issues.extend(_validate_observation(o, key, i, comp_ids, arm_ids,
                                            subject_ids, seen, family))
    _validate_derived(rec, key, issues, {o.get("id"): (o.get("result") or {}) for o in obs
                                         if isinstance(o, dict) and isinstance(o.get("result"), dict)})
    return issues


def _validate_study(rec, key, issues) -> str | None:
    study = rec.get("study")
    if not isinstance(study, dict):
        _err(issues, key, "study: block is required")
        return None
    where = f"{key}.study"
    if study.get("key") != key:
        _err(issues, where, f"key is {study.get('key')!r} but the filename says {key!r}")
    if study.get("key") and not KEY_RE.match(str(study["key"])):
        _err(issues, where, "key must be lowercase-hyphenated ASCII (the author-year citation key)")
    # `release:` names a research release in this repo's research layer, for a
    # study THIS project produced rather than one it read. A release already
    # carries title, authors, version and date, so requiring a hand-written
    # `citation` beside it would be a second copy of facts that live one file
    # away — the drift shape this repo has lost weeks to on DOIs. So exactly
    # one of the two is required, and neither may be absent: a record whose
    # source cannot be named is not evidence of anything.
    #
    # The ref is shape-checked here and RESOLVED in research_lib, which also
    # checks that the release names this record back. Resolving it here would
    # make the evidence layer import the research layer, and research_lib
    # already imports this module for its vocabularies.
    release = study.get("release")
    if release is not None:
        if not isinstance(release, dict):
            _err(issues, where, "release must be a mapping {ref, version}")
            release = {}
        else:
            _str(issues, f"{where}.release", release.get("ref"), "ref", required=True)
            _str(issues, f"{where}.release", release.get("version"), "version", required=True)
    if release is None:
        _str(issues, where, study.get("citation"), "citation", required=True)
    else:
        # A citation may still be written out beside a release, and is then
        # just a string; compile_observations falls back to the release when
        # it is absent.
        _str(issues, where, study.get("citation"), "citation")
    # doi: absent means not established; explicit null means a human
    # established none is registered. Both legal; a non-string non-null is not.
    if "doi" in study and study["doi"] is not None and not isinstance(study["doi"], str):
        _err(issues, where, "doi must be a string or null (null = established that none exists)")

    design = study.get("design") or {}
    if not isinstance(design, dict):
        _err(issues, where, "design must be a mapping")
        design = {}
    family = design.get("family")
    _enum(issues, f"{where}.design", family, DESIGN_FAMILIES, "family", required=True)
    _str(issues, f"{where}.design", design.get("design_detail"), "design_detail")
    prereg = design.get("preregistration")
    if prereg is not None:
        wp = f"{where}.design.preregistration"
        if not isinstance(prereg, dict):
            _err(issues, wp, "must be a mapping {status, registry, id, source_quote}")
        else:
            _enum(issues, wp, prereg.get("status"), PREREGISTRATION_STATUS, "status",
                  required=True)
            for f in ("registry", "id", "source_quote"):
                _str(issues, wp, prereg.get(f), f)
            if prereg.get("status") == "preregistered" and not (prereg.get("registry")
                                                                or prereg.get("id")):
                _err(issues, wp, "status is 'preregistered' but neither registry nor id is "
                                 "given; say where, or it is an assertion with nothing behind it")

    pubstat = study.get("publication_status")
    if pubstat is not None:
        wp = f"{where}.publication_status"
        if not isinstance(pubstat, dict):
            _err(issues, wp, "must be a mapping {status, date, notice, note}")
        else:
            _enum(issues, wp, pubstat.get("status"), PUBLICATION_STATUS, "status",
                  required=True)
            # Where the withdrawal is stated is required: a status with nothing
            # behind it is an assertion, the same rule as a preregistration.
            _str(issues, wp, pubstat.get("notice"), "notice", required=True)
            _str(issues, wp, pubstat.get("note"), "note")
            d = pubstat.get("date")
            if d is not None and not isinstance(d, date):
                try:
                    date.fromisoformat(str(d))
                except ValueError:
                    _err(issues, wp, "date must be a date or an ISO date string")

    synth = study.get("synthesis")
    if family in SYNTHESIS_FAMILIES:
        if not isinstance(synth, dict):
            _err(issues, where, f"design.family is {family!r} so `synthesis:` is required — "
                                f"the method by which results were pooled is the design")
        else:
            _validate_synthesis(synth, f"{where}.synthesis", issues)
    elif synth is not None:
        _err(issues, where, f"`synthesis:` is present but design.family is {family!r}; "
                            f"it belongs only to {' or '.join(sorted(SYNTHESIS_FAMILIES))}")
    return family


def _validate_synthesis(synth, where, issues):
    _str(issues, where, synth.get("model"), "model", required=True)
    _str(issues, where, synth.get("heterogeneity_statistic"), "heterogeneity_statistic")
    for f in ("quality_tool", "certainty_framework", "reporting_guideline"):
        _str(issues, where, synth.get(f), f)
    search = synth.get("search")
    if search is not None and not isinstance(search, dict):
        _err(issues, where, "search must be a mapping")
    # The third epistemic state, alongside absent and `unreported`: the authors
    # TRIED and could not. Losing the attempt loses a fact about the evidence
    # base, not about the reporting.
    for i, a in enumerate(synth.get("attempted_but_precluded") or []):
        w = f"{where}.attempted_but_precluded[{i}]"
        if not isinstance(a, dict):
            _err(issues, w, "must be a mapping with analysis and reason")
            continue
        _str(issues, w, a.get("analysis"), "analysis", required=True)
        _str(issues, w, a.get("reason"), "reason", required=True)


def _validate_provenance(rec, key, issues):
    prov = rec.get("provenance")
    where = f"{key}.provenance"
    if not isinstance(prov, dict):
        _err(issues, key, "provenance: block is required — a research-derived record must stay "
                          "distinguishable from runtime, synthetic and LLM-proposed data")
        return
    _enum(issues, where, prov.get("source_type"), SOURCE_TYPES, "source_type", required=True)
    _enum(issues, where, prov.get("verification"), VERIFICATION_STATES, "verification")
    for f in ("extracted_by", "extraction_method"):
        _str(issues, where, prov.get(f), f, required=True)
    at = prov.get("extracted_at")
    if at is None or at == "":
        _err(issues, where, "extracted_at is required")
    elif not isinstance(at, (str, date)):
        _err(issues, where, "extracted_at must be a date or an ISO date string")
    # Same rule as a page's `verified:` and as authorities.ndjson: a machine
    # may not certify its own extraction.
    if prov.get("verification") == "human-reviewed" \
            and not str(prov.get("verified_by") or "").startswith("human:"):
        _err(issues, where, "verification is 'human-reviewed' but verified_by is not a "
                            "human:<id> — an agent must never mark its own extraction reviewed")


def _validate_appears_in(rec, key, issues, claim_index):
    """Optional, and validated when present.

    v1 required it. That was backwards: the store is keyed by STUDY, and a
    structured record of a real study is valid evidence whether or not anyone
    has yet written an argument that appeals to it — requiring a claim first
    makes the evidence layer depend on the argument layer. The ratchet is
    kept where it belongs: a listed claim and anchor must still resolve, so a
    rename fails here rather than silently orphaning the record.
    `check_observations.py --summary` reports records nothing cites."""
    appears = rec.get("appears_in")
    if appears is None:
        return
    if not isinstance(appears, list):
        _err(issues, key, "appears_in must be a list (possibly empty)")
        return
    for i, ref in enumerate(appears):
        where = f"{key}.appears_in[{i}]"
        if not isinstance(ref, dict):
            _err(issues, where, "must be a mapping with claim and anchor")
            continue
        slug, anchor = ref.get("claim"), ref.get("anchor")
        _str(issues, where, slug, "claim", required=True)
        # The direction of the edge, required. See BEARINGS above.
        _enum(issues, where, ref.get("bearing"), BEARINGS, "bearing", required=True)
        # The anchor is OPTIONAL, and that is the separation between the two
        # layers rather than a relaxation. A record may name the proposition it
        # bears on before anybody has written it into that claim's argument —
        # which is the normal state for new evidence, and the state this repo
        # wants, because promoting evidence into a claim's `## Evidence` is an
        # editorial act and must stay one. When an anchor IS given it is still
        # ratcheted: a rename fails here instead of silently orphaning.
        _str(issues, where, anchor, "anchor")
        if claim_index is not None and slug:
            anchors = claim_index.get(slug)
            if anchors is None:
                _err(issues, where, f"claims/{slug}.md does not exist")
            elif anchor and anchor not in anchors:
                _err(issues, where, f"claims/{slug}.md has no '### ' evidence heading with "
                                    f"anchor {anchor!r} (it has: "
                                    f"{', '.join(sorted(anchors)) or 'none'})")


def _validate_evidence_base(rec, key, issues, family) -> set:
    """What the results are ABOUT. Returns the set of arm ids."""
    eb = rec.get("evidence_base")
    where = f"{key}.evidence_base"
    if not isinstance(eb, dict):
        _err(issues, key, "evidence_base: block is required")
        return set(), set()

    _enum(issues, where, eb.get("unit"), COUNT_UNITS, "unit", required=True)
    _count(issues, where, eb.get("size"), "size", required=True)
    # The size and the unit have to agree, or the record says two things.
    if isinstance(eb.get("size"), dict) and eb.get("unit") \
            and eb["size"].get("unit") not in (None, eb["unit"]):
        _err(issues, where, f"unit is {eb['unit']!r} but size.unit is "
                            f"{eb['size'].get('unit')!r}")
    # A synthesis is counted in studies (or reports). Counting it in
    # participants is the v1 mistake: 3371 participants is a real fact about
    # this synthesis and it is NOT the number of things it pooled.
    if family in SYNTHESIS_FAMILIES and eb.get("unit") not in ("studies", "reports", "effect-sizes"):
        _err(issues, where, f"design.family is {family!r} but evidence_base.unit is "
                            f"{eb.get('unit')!r} — a synthesis is counted in what it pooled; "
                            f"put the participant total in additional_sizes")
    # THE CLUSTER CASE. `size` is what was ANALYSED; `allocation` is what was
    # RANDOMISED. When they differ the study is clustered, every contrast is
    # estimated at the allocation level, and reading `size` as the effective
    # sample overstates precision — in the fixture, the group contrasts carry
    # df = 16 (20 classes minus 4 conditions) while 370 students were measured.
    alloc = eb.get("allocation")
    if alloc is not None:
        _count(issues, where, alloc, "allocation", required=True)
        if isinstance(alloc, dict) and alloc.get("unit") == eb.get("unit"):
            _err(issues, where, f"allocation.unit equals evidence_base.unit "
                                f"({eb.get('unit')!r}) — allocation records the unit "
                                f"RANDOMISED when it differs from the unit analysed; "
                                f"omit it when they are the same")
    if family == "cluster-randomized-controlled-trial" and alloc is None:
        _err(issues, where, "design.family is 'cluster-randomized-controlled-trial' but "
                            "evidence_base.allocation is absent — the unit randomised is "
                            "what makes it a cluster design and what every contrast is "
                            "estimated at")
    if alloc is not None and family not in ("cluster-randomized-controlled-trial",
                                            "quasi-experimental", "observational"):
        _err(issues, where, f"evidence_base.allocation is present but design.family is "
                            f"{family!r}; a differing allocation unit means the design is "
                            f"clustered and the family should say so")

    for i, s in enumerate(eb.get("additional_sizes") or []):
        w = f"{where}.additional_sizes[{i}]"
        _count(issues, w, s, "additional size", required=True)
        if isinstance(s, dict):
            _str(issues, w, s.get("note"), "note", required=True)

    for block in ("population", "context"):
        if eb.get(block) is not None and not isinstance(eb[block], dict):
            _err(issues, where, f"{block} must be a mapping")
    if isinstance(eb.get("population"), dict) and "age" in eb["population"]:
        _validate_age(issues, f"{where}.population", eb["population"]["age"])

    # How the base VARIES. A single sample has one population; a corpus of 23
    # studies has a distribution over populations, and flattening that to a
    # description loses the thing that makes pooling questionable.
    for i, v in enumerate(eb.get("variation") or []):
        w = f"{where}.variation[{i}]"
        if not isinstance(v, dict):
            _err(issues, w, "must be a mapping with dimension and distribution")
            continue
        _str(issues, w, v.get("dimension"), "dimension", required=True)
        _str(issues, w, v.get("distribution"), "distribution", required=True)

    # NAMED INDIVIDUALS. In a group design the people are a sample and only
    # their count matters. In a single-case design each participant is a
    # separate replication of the whole experiment, the findings differ by
    # person, and "three of the four maintained" is only meaningful if you can
    # say which one did not. So the subjects belong to the evidence base — they
    # do not vary per observation — and each observation names the one it is
    # about. Absent for every group design, which is most of the store.
    subject_ids: set = set()
    for i, s in enumerate(eb.get("subjects") or []):
        w = f"{where}.subjects[{i}]"
        if not isinstance(s, dict):
            _err(issues, w, "must be a mapping with id and description")
            continue
        sid = s.get("id")
        _str(issues, w, sid, "id", required=True)
        if sid in subject_ids:
            _err(issues, w, f"duplicate subject id {sid!r}")
        subject_ids.add(sid)
        _str(issues, w, s.get("description"), "description", required=True)

    arm_ids: set = set()
    arms = eb.get("arms")
    if arms is None:
        arms = []
    if not isinstance(arms, list):
        _err(issues, where, "arms must be a list (possibly empty)")
        arms = []
    for i, arm in enumerate(arms):
        w = f"{where}.arms[{i}]"
        if not isinstance(arm, dict):
            _err(issues, w, "must be a mapping")
            continue
        aid = arm.get("id")
        _str(issues, w, aid, "id", required=True)
        if aid in arm_ids:
            _err(issues, w, f"duplicate arm id {aid!r}")
        arm_ids.add(aid)
        if "role" in arm:
            _err(issues, w, "`role` was removed in schema 2: an arm's role varies by "
                            "comparison, and index_arm/reference_arm already carry it")
        _str(issues, w, arm.get("description"), "description", required=True)
        if arm.get("size") is not None:
            _count(issues, w, arm.get("size"), "size")
        # Symmetric with evidence_base: five classes AND ~92 students per arm
        # are two facts, and one `size` slot could only hold one of them.
        if arm.get("allocation") is not None:
            _count(issues, w, arm.get("allocation"), "allocation")
        _elements(arm.get("elements"), issues, w)
        delivery = arm.get("delivery")
        if delivery is not None:
            if not isinstance(delivery, dict):
                _err(issues, w, "delivery must be a mapping {grouping, role, basis}")
            else:
                wd = f"{w}.delivery"
                _enum(issues, wd, delivery.get("grouping"), DELIVERY_GROUPING, "grouping")
                _enum(issues, wd, delivery.get("role"), DELIVERY_ROLE, "role")
                if delivery.get("grouping") is None and delivery.get("role") is None:
                    _err(issues, wd, "delivery needs a grouping or a role; omit the block "
                                     "rather than leave both empty")
                _enum(issues, wd, delivery.get("basis"), ROLE_BASIS, "basis", required=True)
    return arm_ids, subject_ids


def _validate_comparisons(rec, key, issues, arm_ids) -> set:
    comparisons = rec.get("comparisons")
    if not isinstance(comparisons, list):
        _err(issues, key, "comparisons must be a list")
        return set()
    comp_ids: set = set()
    used: set = set()
    for i, comp in enumerate(comparisons):
        where = f"{key}.comparisons[{i}]"
        if not isinstance(comp, dict):
            _err(issues, where, "must be a mapping")
            continue
        cid = comp.get("id")
        _str(issues, where, cid, "id", required=True)
        if cid in comp_ids:
            _err(issues, where, f"duplicate comparison id {cid!r}")
        comp_ids.add(cid)
        kind = comp.get("kind")
        _enum(issues, where, kind, COMPARISON_KINDS, "kind", required=True)
        _str(issues, where, comp.get("description"), "description", required=True)
        # Not every contrast is pairwise. Rosario et al. use Helmert contrasts,
        # where H1 sets control against the MEAN of three treatment arms — the
        # arm lists already carry which arms are on which side, and this
        # carries the weighting, copied from the source. Absent for an
        # ordinary pairwise contrast, where the weights are implied.
        _enum(issues, where, comp.get("evidence_route"), EVIDENCE_ROUTES, "evidence_route")
        contrast = comp.get("contrast")
        if contrast is not None:
            if not isinstance(contrast, dict):
                _err(issues, where, "contrast must be a mapping")
            else:
                _str(issues, where, contrast.get("method"), "contrast.method", required=True)
                coeffs = contrast.get("coefficients")
                if coeffs is not None and not isinstance(coeffs, dict):
                    _err(issues, where, "contrast.coefficients must be a mapping of "
                                        "arm id -> weight, as the source prints it")
                for arm_id in (coeffs or {}):
                    if arm_id not in arm_ids:
                        _err(issues, where, f"contrast.coefficients names {arm_id!r}, "
                                            f"which is not an arm id")
        # Arms are what make a multi-arm design representable: three arms give
        # three pairwise contrasts, and each observation says which one it is.
        #
        # Either side may name MORE THAN ONE arm. That is the smallest
        # representation of a heterogeneous comparator, and it exists because
        # Martinengo et al. pool three studies of which two compared against
        # massed online education and one against no intervention at all. The
        # paper reports one estimate, so it stays one observation — but "the
        # comparator is two configurations" is part of the relational
        # structure and has to be readable without parsing prose.
        for field in ("index_arm", "reference_arm"):
            named = arms_named(comp.get(field))
            if not named:
                if kind not in ("none", "within-subject-baseline"):
                    _err(issues, where, f"{field} is required for kind {kind!r} — name the "
                                        f"arm(s) in evidence_base.arms this contrast is over")
            for arm in named:
                if arm not in arm_ids:
                    _err(issues, where, f"{field} names {arm!r}, which is not an id in "
                                        f"evidence_base.arms "
                                        f"({', '.join(sorted(arm_ids)) or 'none'})")
                used.add(arm)

    # An arm nothing contrasts is dead data, and this is the invariant `role`
    # was standing in for without enforcing. A within-subject comparison may
    # name its index arm — "this configuration against its own earlier state" —
    # which is how a single-group study's one arm gets used. An arm named by an
    # observation's `arm_ref` counts as used too: a SUCRA is a result about
    # that arm even though it contrasts nothing.
    for o in rec.get("observations") or []:
        if isinstance(o, dict):
            used |= set(arms_named(o.get("arm_ref")))
    for orphan in sorted(arm_ids - used):
        _err(issues, f"{key}.evidence_base.arms",
             f"arm {orphan!r} is named by no comparison — an arm nothing is "
             f"contrasted against or with cannot be reached from any observation")
    return comp_ids


def _validate_observation(o, key, i, comp_ids, arm_ids, subject_ids, seen, family) -> list:
    issues: list = []
    where = f"{key}.observations[{i}]"
    if not isinstance(o, dict):
        return [f"{where}: must be a mapping"]
    oid = o.get("id")
    _str(issues, where, oid, "id", required=True)
    if oid:
        where = f"{key}/{oid}"
        if oid in seen:
            _err(issues, where, "duplicate observation id within this study")
        seen.add(oid)

    # Which declared analysis produced this result. Only meaningful when the
    # study is a release of ours: it closes the chain claim <- evidence <-
    # analysis <- dataset <- release <- protocol, so "why does the wiki believe
    # this" reaches the code and the data rather than stopping at a citation.
    # Resolved in research_lib against the release's `analyses:` ids.
    _str(issues, where, o.get("analysis_ref"), "analysis_ref")

    # The analysed sample for THIS result, which is routinely not the study's.
    # Jeon & Lee's comprehension ANOVA is F(2,59) on 62 of the 67 randomised.
    if o.get("sample") is not None:
        _count(issues, where, o.get("sample"), "sample")

    out = o.get("outcome")
    if not isinstance(out, dict):
        _err(issues, where, "outcome: block is required")
        out = {}
    _str(issues, where, out.get("construct"), "outcome.construct", required=True)
    _str(issues, where, out.get("source_language"), "outcome.source_language", required=True)
    _str(issues, where, out.get("measure"), "outcome.measure")
    _enum(issues, where, out.get("direction"), DIRECTIONS, "outcome.direction")
    # Required, with `other` + `role_basis: ambiguous` as the way to DECLINE
    # rather than to guess — the classification is never forced, but silence
    # about it is not an option. Made required after an editing pass deleted
    # `outcome.role` from all 21 observations and the validator passed: an
    # optional field cannot tell "nobody classified this" from "a regex ate it".
    _enum(issues, where, out.get("role"), OUTCOME_ROLES, "outcome.role", required=True)
    _enum(issues, where, out.get("role_basis"), ROLE_BASIS, "outcome.role_basis",
          required=bool(out.get("role")))
    for j, v in enumerate(out.get("valued_by") or []):
        w = f"{where}.outcome.valued_by[{j}]"
        if not isinstance(v, dict):
            _err(issues, w, "must be a mapping with actor and basis")
            continue
        _enum(issues, w, v.get("actor"), ACTORS, "actor")
        _str(issues, w, v.get("basis"), "basis", required=True)
    _anchors(out.get("anchors"), issues, f"{where}.outcome")

    t = o.get("time")
    if not isinstance(t, dict):
        _err(issues, where, "time: block is required — an immediate effect and a "
                            "three-month effect are different observations")
        t = {}
    _str(issues, where, t.get("label"), "time.label", required=True)
    off = t.get("offset")
    if off is not None:
        if not isinstance(off, dict):
            _err(issues, where, "time.offset must be a mapping {value, unit, from}")
        else:
            if not isinstance(off.get("value"), (int, float)):
                _err(issues, where, "time.offset.value must be a number")
            _enum(issues, where, off.get("unit"), TIME_UNITS, "time.offset.unit")
            _str(issues, where, off.get("from"), "time.offset.from", required=True)

    issues.extend(_validate_result(o, where, family))

    # An observation is ABOUT either a contrast or a single arm. Nearly always
    # a contrast — but a network meta-analysis's SUCRA is a ranking of one arm
    # within the whole network, resting on no comparison at all, and forcing it
    # into a synthetic "against everything else" contrast would invent a
    # comparison the source never made. Exactly one of the two.
    cref, aref = o.get("comparison_ref"), o.get("arm_ref")
    if (cref is None) == (aref is None):
        _err(issues, where, "exactly one of comparison_ref or arm_ref is required — an "
                            "observation is about a contrast between configurations OR "
                            "about one configuration's standing, never both and never "
                            "neither")
    if cref is not None and cref not in comp_ids:
        _err(issues, where, f"comparison_ref {cref!r} names no entry in this study's "
                            f"comparisons ({', '.join(sorted(comp_ids)) or 'none defined'})")
    sref = o.get("subject_ref")
    if sref is not None and sref not in subject_ids:
        _err(issues, where, f"subject_ref {sref!r} is not an id in evidence_base.subjects "
                            f"({', '.join(sorted(subject_ids)) or 'none declared'})")
    # An arm reference may name several arms, exactly as a comparison side may:
    # Gupta & Zheng print one mean for higher-prior-knowledge learners with
    # completion examples, pooled over the easy and the difficult cells.
    if aref is not None and not arms_named(aref):
        _err(issues, where, f"arm_ref must be an arm id or a list of arm ids (got {aref!r})")
    for a in arms_named(aref):
        if a not in arm_ids:
            _err(issues, where, f"arm_ref {a!r} is not an id in evidence_base.arms "
                                f"({', '.join(sorted(arm_ids)) or 'none'})")
    mt = (o.get("result") or {}).get("measure_type") if isinstance(o.get("result"), dict) else None
    if mt == "mean" and aref is None:
        _err(issues, where, "a `mean` result describes one configuration and must name it "
                            "with arm_ref; a difference between two arms is a "
                            "mean_difference on a comparison")

    mods = o.get("moderators") or {}
    if not isinstance(mods, dict):
        _err(issues, where, "moderators must be a mapping with `reported` and/or `candidate`")
        mods = {}
    for j, m in enumerate(mods.get("reported") or []):
        w = f"{where}.moderators.reported[{j}]"
        if not isinstance(m, dict):
            _err(issues, w, "must be a mapping with variable and relationship")
            continue
        _str(issues, w, m.get("variable"), "variable", required=True)
        _str(issues, w, m.get("relationship"), "relationship", required=True)
        # `reported` asserts the study said it. A plausible explanation belongs
        # in `candidate`, where nothing downstream reads it as a finding.
        _str(issues, w, m.get("source_quote"), "source_quote", required=True)

    obsv = o.get("observability")
    if not isinstance(obsv, dict):
        _err(issues, where, "observability: block is required — absence of a detail must be "
                            "sayable, so it is not read as absence of an effect")
        obsv = {}
    for f in ("population_detail", "implementation_detail", "outcome_timing", "effect_size"):
        _enum(issues, where, obsv.get(f), OBSERVABILITY_STATES, f"observability.{f}", required=True)
    # Optional fifth: only meaningful for a pooled estimate, so not required
    # on the primary studies that make up most of the store.
    _enum(issues, where, obsv.get("pooled_k"), OBSERVABILITY_STATES, "observability.pooled_k")

    r = o.get("result") or {}
    if (obsv.get("effect_size") == "unreported"
            and r.get("measure_type") in EFFECT_MEASURE_TYPES
            and r.get("estimate") is not None):
        _err(issues, where, "observability.effect_size says 'unreported' but result.estimate "
                            "carries an effect estimate")

    _validate_impact_context(o.get("impact_context"), where, issues)

    _str(issues, where, o.get("source_quote"), "source_quote", required=True)
    return issues


# What a reported effect needs, beyond the record, before it can be read against an
# external benchmark such as Kraft (2020). Only fields the record does not already
# carry live here: assignment, metric, value, interval, horizon, comparator and
# objective are derived from study.design, result, time, comparisons and outcome by
# scripts/impact_benchmarks.py, so they are never written twice. Optional, because an
# observation is complete without a benchmark reading; when present, every field is
# validated and "unknown" is a legal, honest value.
# The values come from evidence-dimensions.json, the one definition shared with the
# evidence-axes coder and the principle-pattern affordances.
try:
    import evidence_dimensions as _dims  # noqa: E402
except ModuleNotFoundError:  # imported as scripts.observation_lib, or from scripts/eval
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import evidence_dimensions as _dims  # noqa: E402
IMPACT_POPULATION_BANDS = set(_dims.values("population_band"))
IMPACT_OUTCOME_CLASSES = set(_dims.values("outcome_class"))
IMPACT_UNITS = set(_dims.values("unit"))
IMPACT_ASSIGNMENT = set(_dims.values("assignment"))


def _validate_impact_context(ctx, where, issues):
    if ctx is None:
        return
    w = f"{where}.impact_context"
    if not isinstance(ctx, dict):
        _err(issues, w, "must be a mapping")
        return
    if not isinstance(ctx.get("verified_against_source"), bool):
        _err(issues, w, "verified_against_source is required and must be true or false: a context "
                        "nobody checked against the source is not one a benchmark may read")
    _enum(issues, w, ctx.get("population_band"), IMPACT_POPULATION_BANDS, "population_band", required=True)
    _enum(issues, w, ctx.get("outcome_class"), IMPACT_OUTCOME_CLASSES, "outcome_class", required=True)
    _enum(issues, w, ctx.get("unit"), IMPACT_UNITS, "unit", required=True)
    _enum(issues, w, ctx.get("assignment"), IMPACT_ASSIGNMENT, "assignment")
    for f in ("learner_start", "measure_alignment", "score_range", "standardization_denominator"):
        _str(issues, w, ctx.get(f), f, required=True)


def _validate_result(o, where, family) -> list:
    issues: list = []
    r = o.get("result")
    if not isinstance(r, dict):
        _err(issues, where, "result: block is required")
        return issues
    mt = r.get("measure_type")
    _enum(issues, where, mt, MEASURE_TYPES, "result.measure_type", required=True)
    # A result holds what the source printed. A calculated value goes in the
    # record's `derived:` list, labelled; it is never written into a result.
    marked = sorted(COMPUTED_MARKERS & set(r))
    if marked:
        _err(issues, where, f"result carries {marked}: a calculated value belongs in the record's "
                            "`derived:` list (source: computed), never in a reported result")
    if "derived" in o:
        _err(issues, where, "derived values sit in the record's `derived:` list, beside "
                            "`observations:`, not on one observation")

    if mt == "qualitative":
        _str(issues, where, r.get("finding"), "result.finding", required=True)
        _enum(issues, where, r.get("perspective"),
              {"participant", "researcher", "mixed"}, "result.perspective")
        if r.get("estimate") is not None:
            _err(issues, where, "a qualitative result must not carry an `estimate` — "
                                "reducing a qualitative finding to a number invents one")

    bound = r.get("bound")
    if bound is not None:
        if not isinstance(bound, dict):
            _err(issues, where, "result.bound must be a mapping {operator, value}")
        else:
            _enum(issues, where, bound.get("operator"), BOUND_OPERATORS,
                  "result.bound.operator", required=True)
            bv = bound.get("value")
            if isinstance(bv, bool) or not isinstance(bv, (int, float)):
                _err(issues, where, f"result.bound.value must be a number (got {bv!r})")
            unknown = set(bound) - {"operator", "value"}
            if unknown:
                _err(issues, where, f"result.bound has unknown field(s) {sorted(unknown)}")
        if r.get("estimate") is not None or r.get("estimate_range") is not None:
            _err(issues, where, "result carries a bound and an estimate: a bound is what the "
                                "source printed INSTEAD of a value, so never both")
        if mt in ("qualitative", "mean"):
            _err(issues, where, f"result.bound is not meaningful with measure_type {mt}")

    if mt == "reliability":
        rel = r.get("reliability")
        if not isinstance(rel, dict):
            _err(issues, where, "a reliability result requires result.reliability: "
                                "{statistic, over} — which coefficient, and computed over "
                                "raters, items, occasions or forms")
        else:
            _enum(issues, where, rel.get("statistic"), RELIABILITY_STATISTICS,
                  "result.reliability.statistic", required=True)
            _enum(issues, where, rel.get("over"), RELIABILITY_FACETS,
                  "result.reliability.over", required=True)
            # The variant, as the source names it: "ICC(2,1), absolute
            # agreement", "quadratic weights". Free text, because the
            # variants are many and only the source's own label is reliable.
            if rel.get("form") is not None:
                _str(issues, where, rel.get("form"), "result.reliability.form")
            lo, hi = (0, 100) if rel.get("statistic") == "percent_agreement" else (-1, 1)
            vals = [r.get("estimate"), (r.get("bound") or {}).get("value")
                    if isinstance(r.get("bound"), dict) else None]
            if isinstance(r.get("estimate_range"), dict):
                vals += [r["estimate_range"].get("lower"), r["estimate_range"].get("upper")]
            for v in vals:
                if isinstance(v, (int, float)) and not lo <= v <= hi:
                    _err(issues, where, f"reliability value {v} lies outside {lo}..{hi} for "
                                        f"{rel.get('statistic')!r}"
                                        + (" (percent agreement is written 0-100)"
                                           if hi == 100 else ""))
        if r.get("estimate") is None and r.get("estimate_range") is None \
                and r.get("bound") is None:
            _err(issues, where, "a reliability result must carry result.estimate, "
                                "result.estimate_range or result.bound")
    elif r.get("reliability") is not None:
        _err(issues, where, "result.reliability is only meaningful with measure_type: reliability")

    if mt == "mean":
        if not isinstance(r.get("estimate"), (int, float)) or isinstance(r.get("estimate"), bool):
            _err(issues, where, "a mean result must carry result.estimate as a number")
        # The scale the mean is on. "11.19" is unreadable without "points out of
        # 25"; a mean with no unit is the bare `n=` problem again.
        _str(issues, where, r.get("unit"), "result.unit", required=True)
        sd = r.get("sd")
        if sd is not None and (isinstance(sd, bool) or not isinstance(sd, (int, float)) or sd < 0):
            _err(issues, where, f"result.sd must be a non-negative number (got {sd!r})")
    elif r.get("sd") is not None:
        _err(issues, where, "result.sd is only meaningful with measure_type: mean; an SD "
                            "printed beside a contrast belongs in `descriptives`")

    for f in ("estimate", "ci_lower", "ci_upper", "standard_error"):
        v = r.get(f)
        if v is not None and not isinstance(v, (int, float)):
            _err(issues, where, f"result.{f} must be a number or absent (got {v!r}); a p-value "
                                f"written as '<.001' belongs in p_value, which is free text")
    # A RANGE ACROSS REPLICATIONS is not an interval around an estimate. A
    # multiple-baseline study reporting "TauU range 0.64-1.06 across four
    # participants" has no pooled point estimate, and the only alternatives
    # without this field are to invent a midpoint or to drop the effect.
    er = r.get("estimate_range")
    if er is not None:
        if not isinstance(er, dict):
            _err(issues, where, "result.estimate_range must be a mapping {lower, upper, over}")
        else:
            for f in ("lower", "upper"):
                if not isinstance(er.get(f), (int, float)):
                    _err(issues, where, f"result.estimate_range.{f} must be a number")
            # What the range is ACROSS. A range over participants and a range
            # over outcomes are different claims.
            _count(issues, where, er.get("over"), "result.estimate_range.over", required=True)
        if r.get("estimate") is not None:
            _err(issues, where, "result carries both estimate and estimate_range — a range "
                                "across replications is what the source reported INSTEAD of "
                                "a point estimate; do not compute one from the other")

    if (r.get("ci_lower") is None) != (r.get("ci_upper") is None):
        _err(issues, where, "result.ci_lower and result.ci_upper must be given together")
    if r.get("ci_lower") is not None:
        _enum(issues, where, r.get("interval_type"), INTERVAL_TYPES,
              "result.interval_type", required=True)

    pb = r.get("publication_bias")
    if pb is not None:
        if not isinstance(pb, dict):
            _err(issues, where, "result.publication_bias must be a mapping")
        else:
            # A completed assessment WITH a finding, as distinct from
            # synthesis.attempted_but_precluded, which records one that could
            # not be run at all. Both are real states and they are not the same.
            _str(issues, where, pb.get("method"), "result.publication_bias.method",
                 required=True)
            _str(issues, where, pb.get("finding"), "result.publication_bias.finding",
                 required=True)

    # --- pooled-estimate fields. Each observation carries its OWN k: the
    # Martinengo knowledge estimate pools 9 studies and the surgical-skills
    # estimate pools 2, out of a corpus of 23. k on the study would be wrong
    # for every observation in it, which is the clearest single reason the
    # middle layer had to stop being one thing.
    if r.get("k") is not None:
        _count(issues, where, r.get("k"), "result.k")
    # A pooled effect must SAY something about k — either the count, or an
    # explicit `observability.pooled_k: unreported`. The rule was
    # k-or-nothing until a network meta-analysis put its per-contrast counts
    # in a figure rather than the text, which left only two ways to satisfy
    # it: invent a k, or violate the schema. That is the absent-vs-unreported
    # distinction this whole schema is built on, missing from its own rule.
    obsv_k = (o.get("observability") or {}).get("pooled_k")
    if family in SYNTHESIS_FAMILIES and mt in EFFECT_MEASURE_TYPES:
        if r.get("k") is None and obsv_k != "unreported":
            _err(issues, where, "a pooled effect from a synthesis must carry result.k — how "
                                "many studies THIS estimate rests on, which is rarely the "
                                "whole corpus — or observability.pooled_k: unreported when "
                                "the source does not print it")
        if r.get("k") is not None and obsv_k == "unreported":
            _err(issues, where, "observability.pooled_k says 'unreported' but result.k "
                                "carries a count")

    het = r.get("heterogeneity")
    if het is not None:
        if not isinstance(het, dict):
            _err(issues, where, "result.heterogeneity must be a mapping")
        else:
            _enum(issues, where, het.get("statistic"), HETEROGENEITY_STATISTICS,
                  "result.heterogeneity.statistic", required=True)
            if not isinstance(het.get("value"), (int, float)):
                _err(issues, where, "result.heterogeneity.value must be a number")

    pi = r.get("prediction_interval")
    if pi is not None:
        if not isinstance(pi, dict):
            _err(issues, where, "result.prediction_interval must be a mapping {lower, upper}")
        else:
            for f in ("lower", "upper"):
                if not isinstance(pi.get(f), (int, float)):
                    _err(issues, where, f"result.prediction_interval.{f} must be a number")
            # A prediction interval is not a confidence interval and must not
            # be derived from one: the CI is about the mean effect, the PI
            # about the next study. Recording a computed PI as reported would
            # be the same act as converting a metric during ingestion.
            _str(issues, where, pi.get("source"), "result.prediction_interval.source",
                 required=True)

    for j, c in enumerate(r.get("clustering") or []):
        w = f"{where}.result.clustering[{j}]"
        if not isinstance(c, dict):
            _err(issues, w, "must be a mapping")
            continue
        _enum(issues, w, c.get("statistic"), CLUSTERING_STATISTICS, "statistic", required=True)
        # `level` is required because a three-level model reports more than one
        # ICC and an unlabelled 0.49 beside an unlabelled 0.11 is unreadable.
        _str(issues, w, c.get("level"), "level", required=True)
        if not isinstance(c.get("value"), (int, float)):
            _err(issues, w, "value must be a number")

    power = r.get("power")
    if power is not None:
        if not isinstance(power, dict):
            _err(issues, where, "result.power must be a mapping")
        else:
            if not isinstance(power.get("value"), (int, float)):
                _err(issues, where, "result.power.value must be a number")
            _enum(issues, where, power.get("kind"), POWER_KINDS, "result.power.kind",
                  required=True)
            _str(issues, where, power.get("test"), "result.power.test", required=True)

    cert = r.get("certainty")
    if cert is not None:
        if not isinstance(cert, dict):
            _err(issues, where, "result.certainty must be a mapping {rating, framework}")
        else:
            _str(issues, where, cert.get("rating"), "result.certainty.rating", required=True)
            _str(issues, where, cert.get("framework"), "result.certainty.framework", required=True)
    return issues


# ------------------------------------------------------------------- loading

EVIDENCE_HEADING_RE = re.compile(r"^### (.+)$", re.M)


_ANCHOR_CACHE: dict = {}   # claim path -> ((mtime_ns, size, inode), anchors)


def claim_evidence_anchors() -> dict:
    """{claim-slug: {anchor-slug, ...}} from every claim page's `## Evidence`.

    Always reflects the files as they are now: each page is stat'ed on every call and re-read when
    its mtime, size or inode changed (as check_citations.load_all_citations does). An ingest calls
    this once per source, over every claim in the wiki."""
    sys.path.insert(0, str(Path(__file__).parent))
    import okf_lib as ok
    index = {}
    entries = sorted((e for e in os.scandir(WIKI_ROOT / "claims")
                      if e.name.endswith(".md") and e.name != "index.md"), key=lambda e: e.name)
    for e in entries:
        st = e.stat()
        sig = (st.st_mtime_ns, st.st_size, st.st_ino)
        hit = _ANCHOR_CACHE.get(e.path)
        if hit is None or hit[0] != sig:
            body = ok.split_frontmatter(Path(e.path).read_text(encoding="utf-8"))[1]
            section = ok.get_section(body, "Evidence") or ""
            hit = (sig, {ok.slugify(h.group(1).strip())
                         for h in EVIDENCE_HEADING_RE.finditer(section)})
            _ANCHOR_CACHE[e.path] = hit
        index[e.name[:-3]] = set(hit[1])
    return index


def load_all(directory: Path | None = None) -> tuple[dict, list]:
    directory = directory or OBS_DIR
    records, errors = {}, []
    if not directory.is_dir():
        return records, errors
    for path in sorted(directory.glob("*.yaml")):
        text = path.read_text(encoding="utf-8")
        try:
            records[path.stem] = yaml.safe_load(text)
        except (yaml.YAMLError, ValueError) as e:
            # ValueError as well as YAMLError: PyYAML's own timestamp
            # constructor raises a bare ValueError on an impossible date
            # (`2026-13-45` -> "month must be in 1..12"), so one typo crashed
            # the whole checker with a traceback instead of reporting one
            # problem in one file.
            errors.append(f"{path.name}: not valid YAML — {e}")
            continue
        errors.extend(find_todos(text, path.name))
    return records, errors


def validate_all(directory: Path | None = None) -> list:
    records, issues = load_all(directory)
    claim_index = claim_evidence_anchors()
    for key, rec in records.items():
        issues.extend(validate_record(rec, key, claim_index))
    return issues


def parse_evidence_for_stub(evidence_section: str) -> list:
    """[(anchor, ascii-key, citation, doi-or-None), ...] from a `## Evidence`."""
    sys.path.insert(0, str(Path(__file__).parent))
    import okf_lib as ok
    out = []
    for src in ok.parse_evidence_sources(evidence_section):
        res = src.get("resource") or ""
        m = re.search(r"doi\.org/(10\.[^\s)]+)", res)
        out.append((src["id"], ascii_key(src["id"]),
                    src.get("title") or src["id"], m.group(1) if m else None))
    return out


def ascii_key(anchor: str) -> str:
    """A study key an author can type, from an anchor that may not be.

    Evidence headings carry names as printed, so anchors arrive spelled
    `pešková-2026`. CLAUDE.md is explicit that a non-ASCII id is an NFC/NFD
    normalisation trap for a repo resolving by string equality — the same
    reasoning that moved Gagne's page to an ASCII slug. Diacritics survive in
    `citation`, where they belong."""
    folded = unicodedata.normalize("NFKD", anchor)
    folded = "".join(c for c in folded if not unicodedata.combining(c))
    folded = re.sub(r"[^a-z0-9]+", "-", folded.lower()).strip("-")
    return folded or anchor
