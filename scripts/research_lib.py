#!/usr/bin/env python3
"""
research_lib.py — the research layer: protocol, release, review.

The wiki's existing kinds record WHAT WE CURRENTLY BELIEVE. This layer records
WHERE THAT CAME FROM and how it can be interrogated:

    Protocol   the rules under which data could be collected and used at all
        v
    Release    one versioned, citable investigation: its question, datasets,
        v      analyses, artifacts, interpretation and limitations
    Evidence   what was actually observed  ->  observations/<study-key>.yaml
        v
    Claim      the proposition                ->  claims/<slug>.md
        ^
    Review     a structured contribution interrogating any of the above

THERE IS NO `evidence/` FOLDER, AND THAT IS THE MAIN DESIGN DECISION HERE
------------------------------------------------------------------------
`observations/` already IS the evidence layer. Its `study:` block is "the
SOURCE — what the report is, and by what method it produced results", and its
observations are the individual results, each with its own arms, comparison,
sample, timepoint, uncertainty and `observability`. A second object called
Evidence would hold the same fields about the same results, and two records of
one finding is the exact drift shape this repo has lost weeks to on DOIs.

So a release does not restate its findings. It names them:

    evidence:
      - ref: <study-key>/<observation-id>

and the observation names the release back, through `study.release`. Both
halves are required to agree, because a half-written edge is worse than none:
it reads as a working link from whichever side you arrive on.

A PROTOCOL IS A CONFIGURATION FILE, NOT A CHECKBOX
--------------------------------------------------
`IRB approved: yes` records that somebody decided, and nothing about what was
decided. What a downstream system actually needs to know is the configuration:
who was recruited, what they consented to, what may be collected, how
identifiable it is, who may see which class of it, how long it is kept, and
what happens when somebody withdraws. Written that way it can be CHECKED —
`check_release_against_protocol` below refuses a release that publishes a
dataset more identifiable than its protocol permits, and one that runs an AI
analysis under a protocol whose consent did not disclose AI processing.

This file records governance. **It does not constitute governance.** A
protocol object is not an IRB, an ethics committee, a DPIA or a legal basis,
and `external_review` exists precisely so that the human review a piece of
research actually needed is named rather than implied. An absent
`external_review` block fails validation; `required: not-determined` is a legal
value and a loud one.

ABSENCE IS NOT A VERDICT (the same rule as everywhere else in this repo)
-----------------------------------------------------------------------
`consent.permitted_uses: {model-training: prohibited}` says somebody
established that this use is not allowed. Omitting the class says nobody has
established anything, and nothing may act on it. The two must never collapse, so the
fields where the difference has consequences are REQUIRED and carry an
explicit `unspecified` value rather than being left out. Same discipline as
`"doi": null` vs an absent `doi`, `crossref_reachable: false` vs `flagged`,
and `classify_doi`'s `error` vs `wrong_paper`.

IMMUTABILITY IS STRUCTURAL, NOT A PROMISE
-----------------------------------------
A version is a FILE: `research/releases/<id>/<version>.yaml`. Publishing 1.1.0
writes a new file and never touches 1.0.0, so "never silently rewrite what an
earlier release claimed" is a property of the layout rather than a rule
somebody has to remember. Which version is current is DERIVED (the highest
semver present) and never stated, because stating it would require editing an
older file to say it is no longer current — reintroducing the edit the layout
exists to prevent.

Reviews are not versioned: a review is one person's assertion at one time. A
changed mind is a new review, and the only permitted self-edit is
`withdrawn:`. Nothing here adjudicates a review — see REVIEW_TYPES.

WHAT IS DELIBERATELY NOT HERE
-----------------------------
No reputation, no scores, no voting, no reviewer ranking, no moderation state,
no `accepted`/`rejected` on a review, no pooled estimate, no promotion of
evidence into a claim's argument. Every one of those is a decision this repo
has no real releases with which to make yet.
"""

from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - environment problem, not data
    print("research_lib needs PyYAML (pip install -r requirements-docs.txt)",
          file=sys.stderr)
    raise

sys.path.insert(0, str(Path(__file__).parent))
import observation_lib as ol

WIKI_ROOT = Path(__file__).parent.parent
RESEARCH_DIR = WIKI_ROOT / "research"
PROTOCOL_DIR = RESEARCH_DIR / "protocols"
RELEASE_DIR = RESEARCH_DIR / "releases"
STUDY_DIR = RESEARCH_DIR / "studies"
REVIEW_DIR = RESEARCH_DIR / "reviews"
ISSUE_DIR = RESEARCH_DIR / "issues"

SCHEMA_VERSION = 1

# The helpers and the shared vocabularies come from observation_lib rather than
# being written again here. `design.family`, `source_type` and the verification
# states mean the same thing about a release as they do about a study, and two
# copies of a closed vocabulary is the defect CLAUDE.md documents fourteen
# times over.
_err, _str, _enum = ol._err, ol._str, ol._enum
DESIGN_FAMILIES = ol.DESIGN_FAMILIES
SOURCE_TYPES = ol.SOURCE_TYPES
VERIFICATION_STATES = ol.VERIFICATION_STATES

ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")

# ------------------------------------------------------------- vocabularies

# ORDERED, most identifiable first. The order is the whole point: it is what
# lets `check_release_against_protocol` say that publishing a pseudonymised
# dataset under a protocol that promised aggregate publication is a violation,
# without anybody writing that rule out per release.
#
# `pseudonymised`, not `pseudonymous`, and that spelling was SETTLED rather than
# chosen. The Lazuli pipeline's row-level vocabulary
# (learning-engine-ai-frontend, experiments/learning-graph) already said
# `pseudonymised`, and two spellings of one concept across two repos is a join
# that breaks silently. This side moved because it is the cheaper and more
# correct side to move: ~21 occurrences in unmerged files here against 16 across
# six files there including a published JSON schema, eight test assertions and
# compiled Parquet — and because GDPR's own term of art is "pseudonymisation"
# (Art 4(5)), so the participle is the closer word. Conceding is not the same as
# fixing the other repo by fiat.
IDENTIFIABILITY = ["identified", "pseudonymised", "deidentified", "aggregate",
                   "not-applicable"]

# Three classes, because the interesting rules are about the boundary between
# them: who may touch the collected data, who may touch derivatives, and what
# leaves the building. A finer taxonomy is easy to add and impossible to
# remove once releases reference it.
ACCESS_CLASSES = ["raw", "derived", "published"]

# Which protocol identifiability ceiling governs each access class. `raw` and
# `derived` are both bounded by what was COLLECTED (a derivative cannot be
# more identifiable than its input); `published` is bounded by what the
# protocol says may be published, which is the promise made to the participant.
ACCESS_CEILING = {"raw": "collected", "derived": "collected",
                  "published": "published"}

CONSENT_MECHANISMS = {"explicit", "broad", "opt-out", "waived",
                      "not-applicable", "unspecified"}

# ON WHAT BASIS MAY THIS DATA BE PROCESSED AT ALL.
#
# Added because the AI-processing check below assumed a consent step exists,
# and for most evidence a knowledge base reasons over, none does. The wiki's
# observations are overwhelmingly SECONDARY: published papers, open corpora,
# data somebody else collected under terms nobody here has read. First-party
# collection is the rare case, and it is the one the original rule was built
# around — so the rule fired on the common case and passed the uncommon one.
#
# A rule that mostly fires on valid work gets routed around, and the way people
# route around this one is by typing `true` into `ai_processing_disclosed`.
# That is strictly worse than a red check: it asserts something about
# participants nobody established, permanently, in a file that reads as
# verified. Naming the basis is how that is avoided without weakening anything.
PROCESSING_BASES = {
    # The data subjects were asked and agreed, for this.
    "participant-consent",
    # They accepted product terms. A basis for operating a product; NOT a
    # research consent, and `permitted_uses` is where that consequence is made
    # checkable (see `lazuli-platform-telemetry`).
    "terms-of-service",
    # The data reached us already published under an open licence granted by a
    # depositor. What the participants were told was told to somebody else,
    # under terms we cannot read. Narrowly guarded, because it relaxes a check.
    "licence",
    # The same shape, a different instrument: the data reached us under written
    # terms of use accepted from a depositor or host — competition rules, a
    # data-use agreement, an archive's access conditions. NOT `terms-of-service`
    # above, which is a product's terms accepted by the data subject themselves.
    # Here, as with `licence`, the instrument is between US and a DEPOSITOR and
    # says nothing about what the participants were told. Guarded identically,
    # because the guards were never about copyright: see INSTRUMENT_BASES.
    "terms-of-use",
    # Nobody has established any basis. Never a pass for anything.
    "not-established",
}

# WHAT A LICENCE BASIS MUST CARRY BEFORE IT RELAXES ANYTHING.
#
# `basis: licence` is the only value that changes what another check does, so
# it is the only one that can be abused, and the guard has to be structural
# rather than advisory. FIVE conditions, all required together:
#
#   1. `consent.licence: {id, ref, holder}` — the actual instrument, who
#      granted it, and where to read it. A basis nobody can look up is a claim.
#   2. `consent.secondary_use_caveats` — a non-empty list saying what is NOT
#      known about what the participants were told. The licence answers what we
#      may do; it does not answer what they agreed to, and the record has to
#      keep those apart rather than let the first stand in for the second.
#   3. `ai_processing_disclosed: not-applicable` — a positive statement that
#      the question does not apply here, rather than `unspecified`, which means
#      nobody looked. The author has to say which of those it is.
#   4. `data.identifiability.collected` is `deidentified` or `aggregate`.
#   5. `consent.sources_uniformly_governed: true` — the relaxation is a claim
#      about EVERY source a release analyses. A protocol governing sources held
#      under different instruments has made it about one of them, and without
#      this a single licensed corpus would buy the relaxation for every other
#      source in the protocol. Added 2026-09-15 from
#      `learning-graph-structure` 1.0.0, whose three sources are held under a
#      licence, a bilateral undertaking, and nothing at all.
#
# CONDITION 4 IS THE ONE THAT MATTERS. It is what stops this becoming a general
# escape hatch: a licence can be granted over data a depositor de-identified
# and published, and cannot conjure a basis for processing identified or
# pseudonymised records. `lazuli-platform-telemetry` collects `pseudonymised`,
# so it structurally cannot reach this path however its consent block is
# written — which is the property to preserve if this is ever changed again.
LICENCE_IDENTIFIABILITY = {"deidentified", "aggregate"}

# PUBLISHED GROUP RESULTS: a table of figures taken from published articles
# (a mean, an effect size, a count for a group), read out by a model. Approved
# by the maintainer on 2026-12-30. There is nobody to disclose anything to: the
# articles are public and give results for groups. The exception belongs to ONE
# DATASET, never to a protocol, so it cannot spread to a release's other data,
# and all of these are required together:
#
#   1. `identifiability: aggregate`. Never a record of one person, which rules
#      out single-case studies that report each participant.
#   2. `individual_records: false`, said outright.
#   3. `article_column` and `place_column`: the columns holding, for every row,
#      the article and the page, table or figure the figure came from.
#   4. `ai_reading`: a sentence in the release saying that a model read the
#      articles, and how its reading was checked or that it was not.
PUBLISHED_RESULTS_KEYS = {"individual_records", "article_column", "place_column",
                          "ai_reading"}

#: `additional_bases` accepts one value the top-level `basis` does not. A
#: protocol covering simulated participants governs a source with no instrument
#: at all, and `not-established` would be wrong — nothing is unestablished,
#: there is nothing to establish. Only legal in the per-source list, because a
#: protocol whose ONLY source is ungoverned has no consent question to record.
# The two bases that rest on a DEPOSITOR'S INSTRUMENT rather than on anything a
# participant was told, mapped to the field naming that instrument. Both relax
# the AI-processing check, under identical conditions.
#
# `licence` came first and its guards were written as if they were about
# licensing. Re-read, not one of them is: a named instrument with a grantor and
# a public reference; an explicit record of what it does NOT settle; a positive
# `not-applicable` so that "nobody looked" cannot pass as "does not apply";
# consent not required; and the claim covering every source. What they establish
# is that the data reached us under a published instrument from a depositor and
# the participants are unreachable — which is as true of a competition's data
# rules as of CC-BY. Generalising the value while keeping every guard is
# therefore not a widening; refusing it would only push authors to file
# instrument-governed corpora under `licence`, which is worse.
INSTRUMENT_BASES = {"licence": "licence", "terms-of-use": "terms_of_use"}

ADDITIONAL_BASES = PROCESSING_BASES | {"none"}

# How age was ESTABLISHED. An inclusion criterion of "18+" is not evidence of
# age; these say what kind of evidence there is, and `not-established` is a
# legal value that a downstream gate must treat as blocking rather than as a
# blank. Ordered strongest first.
AGE_ASSURANCE_METHODS = {
    "verified-document",       # an identity document was checked
    "verified-third-party",    # an external assurance provider attested it
    "self-attested",           # the learner ticked a box; nothing checked it
    "inferred",                # derived from enrolment route or similar
    "not-established",         # nobody knows, and the protocol says so
}

# WHAT THE DATA MAY BE USED FOR — a closed vocabulary, because the first real
# protocol immediately needed a use it could refuse.
#
# Learning telemetry collected under terms of service, with no research consent
# step, may legitimately be used to check that a pipeline works and may NOT be
# published as research. Written as free text that distinction is a sentence
# nobody reads; written as classes it is `check_release_against_protocol`
# refusing a release, which is the only form of the rule that holds.
#
# `model-training` is here because being able to say `prohibited` about it out
# loud, permanently, in a file a release is checked against, is worth more than
# the same sentence in a privacy policy.
USE_CLASSES = {
    "internal-pipeline-validation",   # does the pipeline work; never leaves the org
    "product-improvement",            # making the courses better for the learners in them
    "research-analysis",              # analysed for research, not necessarily published
    "research-publication",           # findings published as a research release
    "secondary-research-by-others",   # investigators outside the collecting team
    "model-training",
    "other",
}

# Three states, never two. `prohibited` says somebody established that this use
# is not allowed — which a later batch can be refused on. An ABSENT class means
# `unspecified`: nobody has established anything, and nothing may rely on it.
# Absence is therefore safe by construction, and adding a class to the
# vocabulary later cannot invalidate an already-frozen protocol file.
USE_STATES = {"permitted", "prohibited", "unspecified"}

RISK_CLASSES = {"minimal", "more-than-minimal", "not-determined"}

# The state of the human review this research actually needed.
#
# Five values rather than a boolean, because the two questions a boolean
# collapses are both load-bearing: whether a body reviewed it, and who decided
# it did not need reviewing. `exempt` means an authority determined so and can
# be named; `not-required` means WE reasoned that no external review applies,
# which is a claim by us and is recorded as one. `not-determined` says nobody
# has established either, which is a normal early state and a loud one.
#
# Deliberately not spelled yes/no: YAML 1.1 reads a bare `yes` as the boolean
# True, so `required: yes` would arrive as `True` and fail a string check for
# reasons no author could see. A vocabulary that cannot be written by accident
# is worth more than one that reads a word better.
EXTERNAL_REVIEW_STATES = {"approved", "exempt", "not-required",
                          "not-determined", "pending"}


# ------------------------------------------------- study-plan vocabularies
#
# EVERY PROTOCOL FIELD ADDED BELOW IS OPTIONAL, and that is forced rather than
# chosen: a protocol version is an immutable file, so a newly-required field
# would retroactively invalidate every protocol already frozen. What the
# addition buys is not enforcement but EXPRESSIBILITY — before it, "nobody
# established this" could not be said at all; after it, an absent field reads
# as unestablished rather than as a question the schema cannot pose.

# BRANY's template requires an explicit include/exclude statement for each of
# these four, and warns that members may not be enrolled unless named in the
# inclusion criteria. `not-addressed` is therefore NOT a synonym for excluded:
# it means nobody stated a position, which is the state that needs fixing.
SPECIAL_POPULATIONS = {"adults-unable-to-consent", "minors", "pregnant-women",
                       "prisoners"}
POPULATION_STANCE = {"included", "excluded", "not-addressed"}

# How consent is recorded. `implied-by-completion` is the anonymous-survey
# shape; `none` is only legal beside a recorded waiver.
CONSENT_DOCUMENTATION = {"written-signed", "written-unsigned", "verbal-scripted",
                         "implied-by-completion", "none"}

WAIVER_KINDS = {"none", "consent", "documentation", "alteration"}

# The five regulatory criteria for a waiver of consent, as fields rather than
# as a paragraph. A waiver justified in prose cannot be checked; these can.
WAIVER_CRITERIA = ("minimal_risk", "impracticable_without_waiver",
                   "identifiable_required", "rights_not_adversely_affected",
                   "debriefing_where_appropriate")

PARENTAL_PERMISSION = {"one-parent", "both-parents", "guardian-or-other",
                       "not-applicable"}
ASSENT_SCOPE = {"all", "some", "none", "not-applicable"}
ASSENT_DOCUMENTATION = {"signed-assent-form", "documented-on-consent-form",
                        "verbal-recorded", "not-documented", "not-applicable"}

BENEFIT_STATES = {"none-to-participants", "direct-benefit-possible",
                  "not-determined"}
RESULTS_SHARING = {"none", "aggregate-to-participants",
                   "individual-to-participants", "not-determined"}
PARTICIPANT_COST = {"none", "time-only", "monetary", "not-determined"}

ENDPOINT_ROLES = {"primary", "secondary", "exploratory", "safety"}

# A study's lifecycle. It changes over time and the file is immutable, so a
# transition is a VERSION BUMP, not an edit — which is the point: a material
# change re-triggers the conformance check instead of quietly superseding its
# result.
STUDY_STATES = {"planned", "approved", "running", "complete", "abandoned"}

# What a MACHINE computed against a ruleset. Never a determination.
CONFORMANCE_RESULTS = {"conforming", "nonconforming", "indeterminate"}

# What a PERSON or an IRB decided. `determination` is never machine-authored,
# for the same reason `append_authority()` refuses a non-`human:` verifier: a
# machine-written determination is an unverified assertion wearing a badge that
# says otherwise. The two blocks are separate so that neither can be mistaken
# for the other, and `not-sought` is the honest default.
DETERMINATION_STATES = {"not-sought", "pending", "not-human-subjects",
                        "exempt", "limited-irb-review", "expedited",
                        "full-board", "refused"}


# A tri-state for every consent flag whose absence would otherwise be read as
# `false`. "Nobody decided" is a state this layer must be able to say out loud.
TRISTATE = {True, False, "unspecified", "not-applicable"}

LOCATION_KINDS = {"url", "doi", "s3", "gcs", "git", "internal", "physical",
                  "not-yet-deposited"}

DATA_FORMATS = {"parquet", "csv", "ndjson", "json", "sqlite", "arrow",
                "audio", "video", "image", "text", "other"}

# What a contribution IS. An EXTENSIBLE controlled vocabulary, not a final
# list: which distinctions real reviewers actually draw is the kind of thing to
# learn from real reviews rather than to decide now. Two beyond the
# commissioning list, because a protocol review and an author reply had no
# other home and would otherwise have been forced into `question`.
REVIEW_TYPES = {
    "question", "methodological_concern", "statistical_concern",
    "governance_concern", "verification", "reanalysis", "replication",
    "boundary_condition", "practice_report", "theoretical_alternative",
    "supporting_evidence", "contradictory_evidence", "response",
}

# WHAT A REVIEW IS NOT ALLOWED TO CARRY, enforced rather than asked for.
#
# A field that records agreement, approval or popularity makes those things
# readable as validity, and once one release writes it every consumer has to
# decide what it means. The schema refuses them by name so that the refusal
# survives the first person who thinks a vote count would be handy.
#
# `bearing` is refused for a different reason: supports/contradicts/qualifies
# already exists, on the edge from an OBSERVATION to a claim, where it is a
# statement about evidence. A review that classified itself that way would be a
# second, incompatible positive/negative axis — and a review is not evidence.
# A review may INTRODUCE evidence; the evidence then bears on the claim.
FORBIDDEN_REVIEW_FIELDS = {
    "positive": "records sentiment, which is not validity",
    "approved": "records agreement, which is not validity",
    "helpful_votes": "records popularity, which is not validity",
    "votes": "records popularity, which is not validity",
    "score": "a ranking belongs to a consumer, computed from the graph, not "
             "stored on the object it would rank",
    "reputation": "a contributor's history is DERIVABLE from their reviews and "
                  "the issues those reviews were confirmed by; a stored copy is "
                  "a second version of it that nothing can check",
    "credentials": "a credential is not a basis — see CONTRIBUTION_BASES",
    "bearing": "supports/contradicts/qualifies is a property of EVIDENCE against "
               "a claim (observations/, appears_in[].bearing). A review may "
               "introduce evidence; it is not evidence",
}

# How a contributor is identified, for a future system that verifies identity.
# NOT implemented here: no authentication, no verification, no proof. The field
# records which state a contributor's identity is CLAIMED to be in, so that the
# distinction exists in the data before anything can act on it.
IDENTITY_STATES = {"public_verified_identity", "verified_pseudonym",
                   "unverified_identity"}

# ---- the assessment block --------------------------------------------------
#
# Properties of the CONTRIBUTION's form, which a future ranking could read,
# instead of properties of how much anybody liked it. Every one is checkable by
# a machine looking at the object and the graph — which is the point: form is
# what automation may judge, and truth is not.
#
# They are author-entered today and expected to become computed. That is why
# each is a tri-state rather than a bare boolean: `unassessed` says nobody has
# evaluated this yet, which is different from evaluating it as false.
ASSESSMENT_FIELDS = ("target_specific", "rationale_present", "evidence_present",
                     "independently_reproduced")

# ---- moderation ------------------------------------------------------------
#
# Conduct, never correctness. The reason codes are deliberately a CLOSED set
# containing only platform-conduct categories: there is no code for "wrong",
# "unfounded", "hostile to the authors" or "disagrees with the release", so a
# harsh methodological critique cannot be moderated away without someone
# inventing a code the schema does not have and failing validation.
#
# `withheld` never means deleted. The object stays in the record with its
# assertion readable; what changes is prominence, and the reason, the policy
# and the mechanism stay attached to it forever.
MODERATION_STATES = {"visible", "limited", "withheld"}
MODERATION_REASONS = {
    "spam", "personal_attack", "harassment", "threat", "impersonation",
    "privacy_violation", "off_topic", "duplicate_submission",
    "illegal_content", "other-conduct",
}
MODERATION_MECHANISMS = {"automated", "human", "automated-then-human"}
APPEAL_STATES = {"none", "requested", "upheld", "overturned"}

# ---- issues ----------------------------------------------------------------

ISSUE_STATES = {"open", "unresolved", "resolved", "withdrawn"}

# What KIND of problem, so that eighteen reviews of one problem can be matched
# to each other. Extensible for the same reason REVIEW_TYPES is.
ISSUE_CATEGORIES = {
    "statistical_assumption", "design_confound", "measurement_validity",
    "data_quality", "reporting_gap", "reproducibility", "generalisability",
    "governance", "interpretation", "other",
}

# A resolution is an ASSERTION BY ITS AUTHOR, not a verdict by the platform,
# which is why `not_supported` and `confirmed` sit in one vocabulary and why
# `decided_by` is required. A resolved issue stays in the record, keeps every
# review that raised it, and can still be targeted by a later review.
RESOLUTION_OUTCOMES = {"confirmed", "partially_confirmed", "not_supported",
                       "superseded", "cannot_be_determined"}

# WHAT GROUNDS THIS CONTRIBUTION — not who the contributor is.
#
# This is the whole of "provenance over prestige" in one field. It is a
# property of the CONTRIBUTION, not of the person: the same reviewer writes one
# review having reproduced the analysis and another having only read the
# release, and those are not equally grounded. Nothing here scores, weights or
# ranks a basis, and a credential is not a basis — `domain-expertise-stated` is
# named `stated` because that is all this layer can honestly record.
CONTRIBUTION_BASES = {
    "reproduced-the-analysis", "reanalysed-the-data", "ran-a-replication",
    "read-the-release", "read-the-protocol", "read-the-artifacts",
    "practitioner-in-this-setting", "participant-in-this-research",
    "domain-expertise-stated", "methodological-expertise-stated",
    "automated-check", "other",
}

# ------------------------------------------------- the pipeline crosswalk
#
# THE OTHER SIDE'S VOCABULARY, recorded so that drift is detectable.
#
# `experiments/learning-graph` in learning-engine-ai-frontend carries governance
# on EVERY ROW (`RawAttempt.identifiability` / `.source_type` / `.consent_basis`
# / `.age_band`) and gates publication from the rows in `report/gate.py`. This
# layer gates it from the protocol. Both are needed — a protocol can permit what
# the rows cannot support, and the rows can be clean under a protocol that never
# authorised publishing — so the two vocabularies have to be relatable.
#
# Recorded here rather than in prose because a crosswalk in a document rots, and
# `check_research.py --crosswalk` fails when a pipeline value has no mapping.
PIPELINE_IDENTIFIABILITY = ["synthetic", "anonymous", "aggregate",
                            "pseudonymised", "identifiable"]
PIPELINE_SOURCE_TYPES = ["human", "synthetic", "research", "reconstructed"]

# Where the two scales differ, the mapping is deliberately CONSERVATIVE — it
# resolves toward the more identifiable reading, because this value feeds a
# publication ceiling and the safe error is refusing a release that could have
# been allowed.
IDENTIFIABILITY_FROM_PIPELINE = {
    # No data subject at all, so the question does not apply.
    "synthetic": "not-applicable",
    # Mapped DOWN to `deidentified`, not across to some stronger word. The
    # pipeline's own schema says "anonymised" is a term of art this dataset does
    # not meet by default, so reading its `anonymous` as true anonymity would
    # assert exactly what it disclaims.
    "anonymous": "deidentified",
    "aggregate": "aggregate",
    "pseudonymised": "pseudonymised",
    # `identifiable` (could be identified) is WEAKER than `identified` (is). It
    # maps onto the stronger value on purpose: for a ceiling, treating a row as
    # more identifiable than it may be is the harmless direction.
    "identifiable": "identified",
}

# `None` means THE ROW DOES NOT DETERMINE THIS, and the crosswalk says so rather
# than picking. That is the whole reason this is a function and not a dict
# lookup at the call site.
SOURCE_TYPE_FROM_PIPELINE = {
    "research": "research",
    "synthetic": "synthetic-simulation",
    # A legacy event reconstructed into an attempt is still runtime learner
    # data. What is LOST in the mapping is the reconstruction itself, which is a
    # statement about extraction fidelity rather than about the data's kind —
    # so it belongs in the observation's `provenance.extraction_method`, and the
    # resolver says so.
    "reconstructed": "runtime-learner-data",
    # AMBIGUOUS, and the ambiguity is real. A person doing the thing is
    # `runtime-learner-data` under ordinary use and `platform-experiment` when
    # the release assigned conditions — and a row cannot know which, because
    # that is a property of the investigation, not of the attempt.
    "human": None,
}


def identifiability_from_pipeline(value: str) -> tuple[str | None, str]:
    """Map a pipeline row's identifiability onto this layer's. (value, note)."""
    # Two distinct failures, and the second is the one that matters: a value the
    # pipeline HAS but this table does not map is drift, not a typo, and it must
    # report rather than raise. The first draft indexed the dict after checking
    # only the list, so exactly that case crashed instead of being caught — found
    # by appending a value to the list and running --crosswalk.
    mapped = IDENTIFIABILITY_FROM_PIPELINE.get(value)
    if mapped is None:
        known = value in PIPELINE_IDENTIFIABILITY
        return None, (
            f"{value!r} is recorded in the pipeline vocabulary but this crosswalk "
            f"maps no value for it — the vocabularies have drifted"
            if known else
            f"{value!r} is not a value this crosswalk knows; the pipeline "
            f"vocabulary it was written against is "
            f"{', '.join(PIPELINE_IDENTIFIABILITY)}")
    if value == "anonymous":
        return mapped, ("read DOWN to `deidentified`: the pipeline's own schema "
                        "disclaims `anonymised` as a term of art it does not meet")
    if value == "identifiable":
        return mapped, ("read UP to `identified`: for a publication ceiling, "
                        "over-stating identifiability is the harmless direction")
    return mapped, "direct"


def source_type_from_pipeline(value: str, *, assigned_conditions: bool | None = None
                              ) -> tuple[str | None, str]:
    """Map a pipeline row's source_type onto this layer's. (value, note).

    `assigned_conditions` disambiguates `human`, and it is NOT defaulted: the
    caller has to have read the release's `research_design` to know. Passing
    nothing gets `None` and an explanation, which is the correct answer to a
    question the row cannot settle."""
    if value not in SOURCE_TYPE_FROM_PIPELINE:
        known = value in PIPELINE_SOURCE_TYPES
        return None, (
            f"{value!r} is recorded in the pipeline vocabulary but this crosswalk "
            f"maps no value for it — the vocabularies have drifted"
            if known else
            f"{value!r} is not a value this crosswalk knows; the pipeline "
            f"vocabulary it was written against is "
            f"{', '.join(PIPELINE_SOURCE_TYPES)}")
    if value == "human":
        if assigned_conditions is True:
            return "platform-experiment", "the release assigned conditions"
        if assigned_conditions is False:
            return "runtime-learner-data", "ordinary use, no conditions assigned"
        return None, ("a human row is `runtime-learner-data` under ordinary use and "
                      "`platform-experiment` when the release assigned conditions; "
                      "the row cannot say which, so read the release's "
                      "research_design and pass assigned_conditions")
    if value == "reconstructed":
        return SOURCE_TYPE_FROM_PIPELINE[value], (
            "the reconstruction is not carried by this field — record it in the "
            "observation's provenance.extraction_method")
    return SOURCE_TYPE_FROM_PIPELINE[value], "direct"


# Reviews attach throughout the graph; that is the point of the layer, and
# nothing is forced to be a child of a release.
#
# `analysis` and `dataset` are here although neither is a first-class object:
# both are declared inside a release, so `<release-id>/<version>/<local-id>`
# addresses one unambiguously today and keeps addressing it if either is
# promoted to its own file later. A concern about one specific analysis is the
# single most likely review to be written, and having nowhere to put it would
# push it up to the release, where it stops being specific.
TARGET_KINDS = {"protocol", "release", "evidence", "claim", "review", "issue",
                "analysis", "dataset"}

# Targets addressed as <release-id>/<version>/<local-id> inside a release.
RELEASE_LOCAL_KINDS = {"analysis": "analyses", "dataset": "datasets"}


# ----------------------------------------------------------------- helpers

def _bool(issues, where, value, field, required=False, allow_tristate=False):
    """A flag whose absence must not be readable as `false`."""
    allowed = TRISTATE if allow_tristate else {True, False}
    if value is None:
        if required:
            _err(issues, where, f"{field} is required — omitting it says nobody "
                                f"established it, which is not the same as false")
        return
    if value not in allowed:
        shown = ", ".join(sorted(str(a) for a in allowed))
        _err(issues, where, f"{field} is {value!r}; expected one of {shown}")


ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _date(issues, where, value, field, required=False):
    """An ISO date, or a real date object — never free text.

    This accepted ANY string until a draft protocol was written with
    `effective_from: "NOT ESTABLISHED"` and validated clean. Dates here are
    load-bearing rather than decorative: `effective_from` decides which protocol
    or study version governs a window, and `released_at` orders a plan against
    the release that claims to fulfil it. A field that silently accepts prose in
    place of a date makes both unanswerable while still reporting zero."""
    if value is None or value == "":
        if required:
            _err(issues, where, f"{field} is required")
        return
    if isinstance(value, date):
        return
    if not isinstance(value, str) or not ISO_DATE_RE.match(value):
        _err(issues, where, f"{field} is {value!r}; it must be an ISO date "
                            f"(YYYY-MM-DD). If the date is not yet known, the field is "
                            f"not yet fillable — prose here reads as a date to every "
                            f"consumer and orders nothing")
        return
    try:
        date.fromisoformat(value)
    except ValueError:
        _err(issues, where, f"{field} is {value!r}, which is not a real date")


def _list_of_str(issues, where, value, field, required=False):
    if value is None:
        if required:
            _err(issues, where, f"{field} is required (an empty list is a legal "
                                f"value and says something; absence does not)")
        return
    if not isinstance(value, list):
        _err(issues, where, f"{field} must be a list")
        return
    for i, v in enumerate(value):
        if not isinstance(v, str) or not v.strip():
            _err(issues, where, f"{field}[{i}] must be a non-empty string")


def semver(version: str) -> tuple:
    m = SEMVER_RE.match(str(version or ""))
    return tuple(int(g) for g in m.groups()) if m else (-1, -1, -1)


def latest(versions) -> str | None:
    """Which version is current — DERIVED, never stated. See the module
    docstring: stating it would mean editing a file that is supposed to be
    frozen the moment its successor exists."""
    versions = [v for v in versions if SEMVER_RE.match(str(v))]
    return max(versions, key=semver) if versions else None


# ----------------------------------------------------------------- loading

def _load_versioned(root: Path) -> tuple[dict, list]:
    """{(id, version): record} from <root>/<id>/<version>.yaml."""
    records, errors = {}, []
    if not root.is_dir():
        return records, errors
    for obj_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        for path in sorted(obj_dir.glob("*.yaml")):
            text = path.read_text(encoding="utf-8")
            try:
                records[(obj_dir.name, path.stem)] = yaml.safe_load(text)
                errors.extend(ol.find_todos(text, str(path.relative_to(WIKI_ROOT))))
            except (yaml.YAMLError, ValueError) as e:
                # ValueError too: PyYAML's timestamp constructor raises a bare
                # one on an impossible date, which crashed the checker rather
                # than reporting a single file.
                errors.append(f"{path.relative_to(WIKI_ROOT)}: not valid YAML — {e}")
    return records, errors


def load_protocols() -> tuple[dict, list]:
    return _load_versioned(PROTOCOL_DIR)


def load_releases() -> tuple[dict, list]:
    return _load_versioned(RELEASE_DIR)


def load_studies() -> tuple[dict, list]:
    return _load_versioned(STUDY_DIR)


def _load_flat(root: Path) -> tuple[dict, list]:
    records, errors = {}, []
    if not root.is_dir():
        return records, errors
    for path in sorted(root.glob("*.yaml")):
        try:
            text = path.read_text(encoding="utf-8")
            records[path.stem] = yaml.safe_load(text)
            errors.extend(ol.find_todos(text, str(path.relative_to(WIKI_ROOT))))
        except (yaml.YAMLError, ValueError) as e:   # see _load_versioned
            errors.append(f"{path.relative_to(WIKI_ROOT)}: not valid YAML — {e}")
    return records, errors


def load_reviews() -> tuple[dict, list]:
    return _load_flat(REVIEW_DIR)


def load_issues() -> tuple[dict, list]:
    return _load_flat(ISSUE_DIR)


# -------------------------------------------------------------- provenance

def _validate_provenance(block, where, issues, *, authors=False):
    """The same shape observations use, for the same reason: a record produced
    by a person, by a pipeline, by a simulation and by a model must stay
    distinguishable after it has been passed along a few times."""
    if not isinstance(block, dict):
        _err(issues, where, "provenance: block is required")
        return
    w = f"{where}.provenance"
    _enum(issues, w, block.get("source_type"), SOURCE_TYPES, "source_type", required=True)
    _enum(issues, w, block.get("verification"), VERIFICATION_STATES, "verification")
    _date(issues, w, block.get("created_at"), "created_at", required=True)
    # Same rule as a page's `verified:`, as authorities.ndjson, and as an
    # observation's extraction: a machine may not certify its own work.
    if block.get("verification") == "human-reviewed" \
            and not str(block.get("verified_by") or "").startswith("human:"):
        _err(issues, w, "verification is 'human-reviewed' but verified_by is not a "
                        "human:<id> — an agent must never mark its own work reviewed")
    if authors:
        people = block.get("authors")
        if not isinstance(people, list) or not people:
            _err(issues, w, "authors: at least one is required")
            return
        for i, person in enumerate(people):
            pw = f"{w}.authors[{i}]"
            if not isinstance(person, dict):
                _err(issues, pw, "must be a mapping with at least `id`")
                continue
            _str(issues, pw, person.get("id"), "id", required=True)
            _str(issues, pw, person.get("role"), "role")


# ---------------------------------------------------------------- protocol

def validate_protocol(rec, pid, version) -> list:
    issues: list = []
    key = f"protocols/{pid}/{version}"
    if not isinstance(rec, dict):
        return [f"{key}: file does not contain a YAML mapping"]
    if rec.get("schema_version") != SCHEMA_VERSION:
        _err(issues, key, f"schema_version is {rec.get('schema_version')!r}; "
                          f"this reader understands {SCHEMA_VERSION}")

    p = rec.get("protocol")
    if not isinstance(p, dict):
        _err(issues, key, "protocol: block is required")
        p = {}
    _validate_identity(p, key, pid, version, issues, PROTOCOL_DIR)
    _str(issues, key, p.get("title"), "protocol.title", required=True)
    _date(issues, key, p.get("effective_from"), "protocol.effective_from", required=True)

    _validate_participants(rec.get("participants"), key, issues)
    _validate_sites(rec.get("sites"), key, issues)
    _validate_consent(rec.get("consent"), key, issues)
    _validate_data(rec.get("data"), key, issues)
    if isinstance(rec.get("data"), dict):
        _validate_subject_privacy(rec["data"].get("subject_privacy"),
                                  f"{key}.data", issues)
    _check_licence_basis_identifiability(rec, key, issues)
    _validate_risks(rec.get("risks"), key, issues)
    _validate_external_review(rec.get("external_review"), key, issues)
    _validate_deviations(rec.get("deviations"), key, issues)
    _validate_provenance(rec.get("provenance"), key, issues)
    return issues


def _validate_identity(block, key, obj_id, version, issues, root):
    """id equals the directory, version equals the filename, and `supersedes`
    points backwards at a file that exists. Nothing points forwards: a file is
    frozen the moment its successor is written, so it cannot be asked to
    mention it."""
    if block.get("id") != obj_id:
        _err(issues, key, f"id is {block.get('id')!r} but the directory says {obj_id!r}")
    elif not ID_RE.match(str(obj_id)):
        _err(issues, key, "id must be lowercase-hyphenated ASCII")
    if block.get("version") != version:
        _err(issues, key, f"version is {block.get('version')!r} but the filename "
                          f"says {version!r}")
    if not SEMVER_RE.match(str(version)):
        _err(issues, key, f"filename {version!r} is not a semantic version (MAJOR.MINOR.PATCH)")
    prev = block.get("supersedes")
    if prev is not None:
        if not (root / str(obj_id) / f"{prev}.yaml").is_file():
            _err(issues, key, f"supersedes {prev!r} but no such version file exists")
        elif semver(prev) >= semver(version):
            _err(issues, key, f"supersedes {prev!r}, which is not earlier than {version!r}")
        # A superseding version that does not say what changed is the silent
        # rewrite the per-version layout exists to prevent, moved one level up.
        _str(issues, key, block.get("change_note"), "change_note", required=True)


def _validate_participants(block, key, issues):
    where = f"{key}.participants"
    if not isinstance(block, dict):
        _err(issues, key, "participants: block is required")
        return
    _str(issues, where, block.get("population"), "population", required=True)
    _str(issues, where, block.get("recruitment"), "recruitment", required=True)
    _list_of_str(issues, where, block.get("inclusion"), "inclusion", required=True)
    _list_of_str(issues, where, block.get("exclusion"), "exclusion", required=True)

    # `[]` here is a claim: somebody looked and identified no vulnerable group.
    # Absence is not, which is why the field is required rather than defaulted.
    vuln = block.get("vulnerable_populations")
    if vuln is None:
        _err(issues, where, "vulnerable_populations is required — an empty list says "
                            "somebody considered the question, absence says nobody did")
    elif not isinstance(vuln, list):
        _err(issues, where, "vulnerable_populations must be a list (possibly empty)")
    else:
        for i, v in enumerate(vuln):
            w = f"{where}.vulnerable_populations[{i}]"
            if not isinstance(v, dict):
                _err(issues, w, "must be a mapping with group and safeguards")
                continue
            _str(issues, w, v.get("group"), "group", required=True)
            _list_of_str(issues, w, v.get("safeguards"), "safeguards", required=True)

    _validate_special_populations(block.get("special_populations"),
                                  f"{where}.special_populations", issues)

    # HOW AGE WAS ESTABLISHED, not just what the criterion says. "18+" as an
    # inclusion criterion means nothing if it is self-attested and unchecked,
    # and the criterion alone cannot say which it is.
    #
    # `jurisdiction` is required alongside it, because a band without one
    # decides nothing: the operative consent age is set per member state
    # (13-16 across the EU under GDPR Art 8, 13 under COPPA). That reasoning is
    # taken from the row-level publication gate in the learning-engine
    # pipeline, which refuses a human row with an age band and no jurisdiction
    # — the two layers have to agree or the protocol permits what the gate
    # blocks.
    age = block.get("age_assurance")
    if not isinstance(age, dict):
        _err(issues, where, "age_assurance: {method, jurisdiction} is required — an age "
                            "criterion does not say how age was established, and "
                            "`not-established` is an answer while silence is not")
    else:
        aw = f"{where}.age_assurance"
        _enum(issues, aw, age.get("method"), AGE_ASSURANCE_METHODS, "method", required=True)
        _str(issues, aw, age.get("jurisdiction"), "jurisdiction", required=True)

    comp = block.get("compensation")
    if not isinstance(comp, dict):
        _err(issues, where, "compensation is required — `{kind: none}` is a value and "
                            "an answer; silence is neither")
    else:
        _str(issues, f"{where}.compensation", comp.get("kind"), "kind", required=True)


def _validate_consent(block, key, issues):
    where = f"{key}.consent"
    if not isinstance(block, dict):
        _err(issues, key, "consent: block is required")
        return
    required_flag = block.get("required")
    _bool(issues, where, required_flag, "required", required=True)
    _enum(issues, where, block.get("mechanism"), CONSENT_MECHANISMS, "mechanism", required=True)
    _bool(issues, where, block.get("ai_processing_disclosed"), "ai_processing_disclosed",
          required=True, allow_tristate=True)
    if block.get("ai_processing_disclosed") is True:
        _str(issues, where, block.get("ai_processing_detail"), "ai_processing_detail",
             required=True)

    # OPTIONAL, and that is not an oversight. Requiring it would invalidate
    # every protocol frozen before it existed, and those files are immutable by
    # construction. An absent basis therefore behaves exactly as before: the
    # AI-processing check demands `ai_processing_disclosed: true` and nothing
    # else will do.
    basis = block.get("basis")
    _enum(issues, where, basis, PROCESSING_BASES, "basis")
    if basis is not None:
        _validate_governance_uniformity(block, where, issues)
    if basis in INSTRUMENT_BASES:
        _validate_licence_basis(block, where, issues)
    # An instrument block under a basis that does not own it names something
    # nothing reads, which is how a record starts looking more governed than it
    # is. Checked OUTSIDE the branch above, because the case that matters most
    # is the one inside it: a `terms_of_use` block sitting under `basis:
    # licence` is the same mistake wearing the other hat, and it would sail
    # through a check that only ran when no instrument basis was claimed.
    for name, owner in (("licence", "licence"), ("terms_of_use", "terms-of-use")):
        if name in block and basis != owner:
            _err(issues, where, f"`{name}` is only meaningful with `basis: {owner}` — "
                                f"an instrument block under any other basis names "
                                f"something nothing reads, which is how a record "
                                f"starts looking more governed than it is")

    # `secondary_research_use` was a separate tri-state flag in the first draft.
    # It is exactly `permitted_uses: {secondary-research-by-others: ...}` said a
    # second way, and two places to state one fact is the drift shape this repo
    # has lost weeks to. Refused by name so it cannot quietly come back.
    if "secondary_research_use" in block:
        _err(issues, where, "`secondary_research_use` is not a consent field: it is "
                            "`permitted_uses: {secondary-research-by-others: permitted "
                            "| prohibited | unspecified}`, said once")

    uses = block.get("permitted_uses")
    if not isinstance(uses, dict):
        _err(issues, where, "permitted_uses must be a mapping of use class to "
                            f"{' | '.join(sorted(USE_STATES))} — a free-text list cannot be "
                            f"checked, and the rule that a release may not publish from "
                            f"data that does not permit it is the whole point of writing "
                            f"the protocol as configuration. Classes: "
                            f"{', '.join(sorted(USE_CLASSES))}")
    else:
        for cls, state in uses.items():
            if cls not in USE_CLASSES:
                _err(issues, f"{where}.permitted_uses", f"{cls!r} is not a use class; "
                             f"expected one of {', '.join(sorted(USE_CLASSES))}")
            _enum(issues, f"{where}.permitted_uses", state, USE_STATES, cls, required=True)
    _str(issues, where, block.get("permitted_uses_note"), "permitted_uses_note")

    # Optional extensions; see the note beside SPECIAL_POPULATIONS.
    _validate_consent_process(block.get("process"), where, issues)
    _validate_consent_waiver(block.get("waiver"), where, issues)
    _validate_consent_minors(block.get("minors"), where, issues)

    if required_flag is True:
        # What the participant was actually shown. This is the field that makes
        # the difference between a protocol and a checkbox: consent is only
        # meaningful for what was disclosed, so the disclosure is the record.
        _list_of_str(issues, where, block.get("information_provided"),
                     "information_provided", required=True)
        w = block.get("withdrawal")
        if not isinstance(w, dict):
            _err(issues, where, "withdrawal: block is required when consent is required")
        else:
            ww = f"{where}.withdrawal"
            _bool(issues, ww, w.get("allowed"), "allowed", required=True)
            if w.get("allowed") is True:
                _str(issues, ww, w.get("mechanism"), "mechanism", required=True)
                # "You may withdraw" and "what happens to what you already gave
                # us" are two promises, and only the second is operational.
                _str(issues, ww, w.get("effect_on_collected_data"),
                     "effect_on_collected_data", required=True)
            # Withdrawal WITHOUT the subject's consent is a separate promise
            # and the template asks for it separately.
            inv = w.get("investigator_initiated")
            if isinstance(inv, dict):
                iw = f"{ww}.investigator_initiated"
                _bool(issues, iw, inv.get("allowed"), "allowed", required=True)
                if inv.get("allowed") is True:
                    _list_of_str(issues, iw, inv.get("circumstances"),
                                 "circumstances", required=True)


def _check_licence_basis_identifiability(rec, key, issues):
    """Condition 4, and the load-bearing one: a licence basis may only be
    claimed over data the depositor de-identified before publishing it.

    Spans `consent` and `data`, so it cannot live in either block's validator.
    A licence is granted by whoever holds the data; it can carry reuse rights
    over de-identified records somebody chose to publish, and it cannot conjure
    a basis for processing records that still identify people. Without this the
    whole basis field is a one-line escape from the AI-processing check, and
    the first protocol to reach for it wrongly would be the one governing
    learner telemetry."""
    consent = rec.get("consent")
    if not isinstance(consent, dict) or consent.get("basis") != "licence":
        return
    data = rec.get("data") if isinstance(rec.get("data"), dict) else {}
    ident = data.get("identifiability") if isinstance(data.get("identifiability"), dict) else {}
    collected = ident.get("collected")
    if collected not in LICENCE_IDENTIFIABILITY:
        _err(issues, f"{key}.consent",
             f"basis is `licence`, but data.identifiability.collected is {collected!r}. "
             f"A licence basis is only available over {' or '.join(sorted(LICENCE_IDENTIFIABILITY))} "
             f"data: a depositor may license reuse of records they de-identified and "
             f"published, and no licence creates a basis for processing records that "
             f"still identify the people in them. If the data are identified or "
             f"pseudonymised, the basis is whatever those people were actually told")


def _validate_governance_uniformity(block, where, issues):
    """`basis` holds ONE value; a protocol may govern sources held under several.

    A protocol covering two corpora — one openly licensed, one used under a
    bilateral undertaking with its depositor — has one `basis` field and two
    instruments. Whichever is recorded, the other is invisible, and the failure
    is silent: the record validates, nothing is wrong on its face, something is
    merely absent.

    It is not symmetric, which is why this is an error rather than a note. The
    value an author reaches for is the one governing the corpus doing the most
    work, and that is usually the PERMISSIVE one; the instrument left out is
    usually the restrictive one, because restrictive arrangements attach to the
    data somebody was careful about. A reader who checks `consent.basis` and
    stops has then read the weakest constraint in the protocol and missed the
    strongest — the exact inversion of what a consent field is for.

    So an author declaring a basis must say whether it covers everything, and
    if it does not, name what else governs. Raised by
    `learning-graph-structure` 1.0.0, whose three sources are held under a
    licence, a bilateral undertaking, and nothing at all."""
    uniform = block.get("sources_uniformly_governed")
    _bool(issues, where, uniform, "sources_uniformly_governed", required=True)
    extra = block.get("additional_bases")

    if uniform is True:
        if extra is not None:
            _err(issues, where, "`additional_bases` is only meaningful when "
                                "`sources_uniformly_governed` is false — listing one "
                                "beside a claim that every source is governed alike "
                                "contradicts the claim")
        return
    if uniform is not False:
        return                      # the _bool above already reported it

    if not isinstance(extra, list) or not extra:
        _err(issues, where, "`sources_uniformly_governed` is false, so "
                            "`additional_bases` is required and non-empty: naming the "
                            "one instrument in `basis` and stopping is how the "
                            "restrictive arrangement disappears from the record")
        return
    for i, e in enumerate(extra):
        ew = f"{where}.additional_bases[{i}]"
        if not isinstance(e, dict):
            _err(issues, ew, "each entry is a mapping of {source, basis, note}")
            continue
        _str(issues, ew, e.get("source"), "source", required=True)
        _enum(issues, ew, e.get("basis"), ADDITIONAL_BASES, "basis", required=True)
        # Prose is required here and nowhere else in this block, because the
        # enum is precisely what could not express this arrangement — that is
        # why the protocol is in this branch at all.
        _str(issues, ew, e.get("note"), "note", required=True)


def _validate_licence_basis(block, where, issues):
    """The conditions above, checked here so a malformed instrument basis fails
    in the protocol that wrote it rather than only in whichever release later
    names it. Applies identically to `licence` and `terms-of-use` — see
    INSTRUMENT_BASES for why the guards were never licence-specific.

    Condition 4 lives in `data`, not `consent`, so it is checked in
    `_validate_protocol_coherence` where both blocks are in hand."""
    basis = block.get("basis")
    field = INSTRUMENT_BASES.get(basis)
    if field is None:
        return
    lic = block.get(field)
    if not isinstance(lic, dict):
        _err(issues, where, f"basis is `{basis}`, so `{field}: {{id, ref, holder}}` is "
                            f"required — the instrument the basis rests on, where to "
                            f"read it, and who granted it. A basis nobody can look up "
                            f"is a claim rather than a basis")
    else:
        lw = f"{where}.{field}"
        _str(issues, lw, lic.get("id"), "id", required=True)
        _str(issues, lw, lic.get("ref"), "ref", required=True)
        # Who granted it, because it is NOT the participant. A depositor can
        # grant reuse rights over what they collected; they cannot
        # retroactively tell their participants what a later team would do.
        # Naming the grantor is what keeps that distinction visible.
        _str(issues, lw, lic.get("holder"), "holder", required=True)

    # What the licence does NOT settle. NON-EMPTY, unlike almost every other
    # list in this schema: elsewhere an empty list is a legal value meaning
    # "somebody considered this and ruled nothing out". Here there is always
    # something unknown — a licence granted by a depositor never establishes
    # what the people in the data were told — so an empty list would be a false
    # statement rather than a modest one.
    caveats = block.get("secondary_use_caveats")
    _list_of_str(issues, where, caveats, "secondary_use_caveats", required=True)
    if isinstance(caveats, list) and not [c for c in caveats
                                          if isinstance(c, str) and c.strip()]:
        _err(issues, where, f"basis is `{basis}`, so `secondary_use_caveats` must be "
                            f"non-empty. The instrument says what we may do; it does "
                            f"not say what the people in the data agreed to, and an "
                            f"empty list here claims those are the same question")

    disclosed = block.get("ai_processing_disclosed")
    if disclosed != "not-applicable":
        _err(issues, where, f"basis is `{basis}`, so `ai_processing_disclosed` must be "
                            f"`not-applicable` — a positive statement that the question "
                            f"does not apply here — and it is {disclosed!r}. "
                            f"`unspecified` means nobody looked, which is a different "
                            f"state and one somebody can still fix by asking; the "
                            f"author has to say which of the two this is")

    if block.get("required") is not False:
        _err(issues, where, f"basis is `{basis}`, so `required` must be false: the "
                            f"basis on which WE process is the instrument, and a "
                            f"research consent we neither sought nor hold cannot also "
                            f"be the basis")

    # NOT AN ERROR HERE, deliberately. A protocol may hold a real licence over one
    # source and other instruments over the rest; saying so is the honest record and
    # it still needs the licence block for the source that has one. What it loses is
    # the relaxation, and that bites in `_licence_basis_holds` — at the release, where
    # an analysis actually reaches for it. Failing the protocol instead would punish
    # the declaration rather than the use, and the way authors route around a rule
    # that punishes honesty is by claiming uniformity they have not got.


def _validate_data(block, key, issues):
    where = f"{key}.data"
    if not isinstance(block, dict):
        _err(issues, key, "data: block is required")
        return
    collected = block.get("collected")
    if not isinstance(collected, list) or not collected:
        _err(issues, where, "collected: at least one item is required")
    else:
        for i, item in enumerate(collected):
            w = f"{where}.collected[{i}]"
            if not isinstance(item, dict):
                _err(issues, w, "must be a mapping with item, purpose and identifiability")
                continue
            _str(issues, w, item.get("item"), "item", required=True)
            # Collection without a stated purpose is the thing data-minimisation
            # rules exist to stop, and it is cheap to require here.
            _str(issues, w, item.get("purpose"), "purpose", required=True)
            _enum(issues, w, item.get("identifiability"), IDENTIFIABILITY,
                  "identifiability", required=True)
    # An empty `prohibited: []` says nobody ruled anything out, which is
    # legal and visible. Absence says nobody considered it, which is not.
    _list_of_str(issues, where, block.get("prohibited"), "prohibited", required=True)

    ident = block.get("identifiability")
    if not isinstance(ident, dict):
        _err(issues, where, "identifiability: {collected, published} is required")
    else:
        for f in ("collected", "published"):
            _enum(issues, f"{where}.identifiability", ident.get(f), IDENTIFIABILITY,
                  f, required=True)

    if isinstance(ident, dict) and ident.get("collected") in ("identified", "pseudonymous"):
        d = block.get("deidentification")
        if not isinstance(d, dict):
            _err(issues, where, f"identifiability.collected is {ident.get('collected')!r}, "
                                f"so deidentification: is required — how the link to a "
                                f"person is broken, and by whom it can be restored")
        else:
            dw = f"{where}.deidentification"
            _str(issues, dw, d.get("method"), "method", required=True)
            _bool(issues, dw, d.get("reversible"), "reversible", required=True)
            if d.get("reversible") is True:
                _str(issues, dw, d.get("key_holder"), "key_holder", required=True)

    ret = block.get("retention")
    if not isinstance(ret, dict):
        _err(issues, where, "retention: block is required")
    else:
        for f in ("raw", "derived"):
            _str(issues, f"{where}.retention", ret.get(f), f, required=True)

    store = block.get("storage")
    if not isinstance(store, dict):
        _err(issues, where, "storage: block is required")
    else:
        sw = f"{where}.storage"
        _str(issues, sw, store.get("location"), "location", required=True)
        # TRI-STATE, and the first real protocol forced it. These were bare
        # booleans, so a protocol written by somebody who had not confirmed the
        # hosting configuration had two options: claim `true`, or claim `false`.
        # Both are assertions about a system nobody had checked, and `false` is
        # the more damaging one to invent — it is a finding, not a blank.
        # `unspecified` is what "nobody established this" looks like, and it is
        # the same distinction this whole layer is built on.
        for f in ("encryption_at_rest", "encryption_in_transit", "access_logging"):
            _bool(issues, sw, store.get(f), f, required=True, allow_tristate=True)

    access = block.get("access")
    if not isinstance(access, dict):
        _err(issues, where, "access: block is required, keyed by access class "
                            f"({', '.join(ACCESS_CLASSES)})")
    else:
        for cls in ACCESS_CLASSES:
            _list_of_str(issues, f"{where}.access", access.get(cls), cls, required=True)
        for cls in access:
            if cls not in ACCESS_CLASSES:
                _err(issues, f"{where}.access", f"{cls!r} is not an access class; "
                                                f"expected {', '.join(ACCESS_CLASSES)}")


def _validate_risks(block, key, issues):
    where = f"{key}.risks"
    if not isinstance(block, dict):
        _err(issues, key, "risks: block is required")
        return
    _enum(issues, where, block.get("classification"), RISK_CLASSES,
          "classification", required=True)
    identified = block.get("identified")
    if not isinstance(identified, list):
        _err(issues, where, "identified must be a list (empty is legal and means "
                            "somebody looked and found none)")
        return
    for i, r in enumerate(identified):
        w = f"{where}.identified[{i}]"
        if not isinstance(r, dict):
            _err(issues, w, "must be a mapping with risk and mitigation")
            continue
        _str(issues, w, r.get("risk"), "risk", required=True)
        # A risk with no stated mitigation is a risk nobody has decided about.
        _str(issues, w, r.get("mitigation"), "mitigation", required=True)
        _validate_risk_dimensions(r, w, issues)


def _validate_external_review(block, key, issues):
    """The block that keeps this layer honest about what it is.

    A machine-readable protocol is not an ethics committee. This field says
    which human or institutional review the research actually needed and
    whether it happened, so that a release can never imply approval it does
    not have. `not-determined` is a legal value and states a real position."""
    where = f"{key}.external_review"
    if not isinstance(block, dict):
        _err(issues, key, "external_review: block is required — a protocol file records "
                          "governance, it does not constitute it, so which external review "
                          "was needed must be stated even when the answer is 'none'")
        return
    status = block.get("status")
    _enum(issues, where, status, EXTERNAL_REVIEW_STATES, "status", required=True)
    if status == "approved":
        # An approval nobody can look up is an assertion, not an approval.
        _str(issues, where, block.get("authority"), "authority", required=True)
        _str(issues, where, block.get("approval_id"), "approval_id", required=True)
        _date(issues, where, block.get("reviewed_at"), "reviewed_at")
    elif status == "exempt":
        _str(issues, where, block.get("authority"), "authority", required=True)
        _str(issues, where, block.get("determination"), "determination", required=True)
    elif status == "not-required":
        # Our own reasoning, recorded as ours. This is the value most likely to
        # be wrong, so it is the one that must show its working.
        _str(issues, where, block.get("determination"), "determination", required=True)
    elif status == "pending":
        _str(issues, where, block.get("authority"), "authority", required=True)


def _validate_deviations(block, key, issues):
    """Appended to a frozen file, and the one place that is allowed.

    A deviation is a fact about the version that was in force when it
    happened. Recording it as a new version would assert that the rules
    changed, which is a different and false statement. Whether this should
    instead be an append-only NDJSON log beside the object — the shape this
    repo already uses for manifest.ndjson and authorities.ndjson — is an open
    question, and is deliberately left open until a real deviation exists."""
    if block is None:
        return
    if not isinstance(block, list):
        _err(issues, f"{key}.deviations", "must be a list")
        return
    for i, d in enumerate(block):
        w = f"{key}.deviations[{i}]"
        if not isinstance(d, dict):
            _err(issues, w, "must be a mapping")
            continue
        _date(issues, w, d.get("at"), "at", required=True)
        _str(issues, w, d.get("description"), "description", required=True)
        _str(issues, w, d.get("reported_to"), "reported_to", required=True)
        _str(issues, w, d.get("resolution"), "resolution")


# ----------------------------------------------------------------- release

DOI_REGISTRARS = {"zenodo", "datacite", "crossref"}
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")


def _validate_release_doi(r, rec, key, issues):
    """`release.doi` is optional, and it is written BEFORE the file is frozen.

    A version is immutable, and a DOI is usually minted after publication,
    which would mean editing a frozen file to add it. So the DOI is RESERVED
    first (scripts/mint_release_doi.py --reserve; Zenodo pre-reserves one per
    version) and written in, and the deposit is published after. The string
    never changes; only its state at the registrar does, and that is looked
    up, never stored, for the same reason "which version is current" is
    derived rather than stated.

    Three refusals. A DOI without its registrar cannot be checked or
    published. A synthetic release may never carry one, because a DOI is
    exactly the badge that makes a record read as real, and a simulation
    wearing one would be the fabricated-citation failure this repo catalogues,
    committed on purpose. And two versions may not share a DOI (checked across
    the layer in _check_release_dois): a version is citable on its own."""
    doi = r.get("doi")
    if doi is None:
        if r.get("doi_registrar") is not None:
            _err(issues, key, "release.doi_registrar is set but release.doi is not")
        return
    if not isinstance(doi, str) or not DOI_RE.match(doi.strip()):
        _err(issues, key, f"release.doi {doi!r} is not a DOI (10.<registrant>/<suffix>, "
                          f"without the https://doi.org/ prefix)")
    _enum(issues, key, r.get("doi_registrar"), DOI_REGISTRARS, "release.doi_registrar",
          required=True)
    source_type = (rec.get("provenance") or {}).get("source_type")
    if source_type != "research":
        _err(issues, key, f"release.doi is set but provenance.source_type is {source_type!r}; "
                          f"only a research release may carry a DOI. A DOI on a simulation, "
                          f"telemetry or a model's proposal reads as a published finding")


def _check_release_dois(releases: dict) -> list:
    """No two release versions may carry the same DOI."""
    seen, issues = {}, []
    for (rid, version), rec in sorted(releases.items()):
        doi = ((rec or {}).get("release") or {}).get("doi")
        if isinstance(doi, str):
            k = doi.strip().lower()
            if k in seen:
                issues.append(f"releases/{rid}/{version}: release.doi {doi!r} is also on "
                              f"releases/{seen[k]} — every version is citable on its own and "
                              f"needs its own DOI")
            else:
                seen[k] = f"{rid}/{version}"
    return issues


def validate_release(rec, rid, version) -> list:
    issues: list = []
    key = f"releases/{rid}/{version}"
    if not isinstance(rec, dict):
        return [f"{key}: file does not contain a YAML mapping"]
    if rec.get("schema_version") != SCHEMA_VERSION:
        _err(issues, key, f"schema_version is {rec.get('schema_version')!r}; "
                          f"this reader understands {SCHEMA_VERSION}")

    r = rec.get("release")
    if not isinstance(r, dict):
        _err(issues, key, "release: block is required")
        r = {}
    _validate_identity(r, key, rid, version, issues, RELEASE_DIR)
    _str(issues, key, r.get("title"), "release.title", required=True)
    # The QUESTION, not the finding. A release that cannot say what it was
    # asking is a paper, not an investigation.
    _str(issues, key, r.get("question"), "release.question", required=True)
    _date(issues, key, r.get("released_at"), "release.released_at", required=True)
    _validate_release_doi(r, rec, key, issues)

    design = rec.get("research_design")
    if not isinstance(design, dict):
        _err(issues, key, "research_design: block is required")
    else:
        _enum(issues, f"{key}.research_design", design.get("family"), DESIGN_FAMILIES,
              "family", required=True)
        _str(issues, f"{key}.research_design", design.get("detail"), "detail")

    # A protocol ref, or an explicit statement of why there is none. A
    # secondary analysis of somebody else's public data genuinely has no
    # protocol of ours; "nobody wrote one down" is a different answer and this
    # forces the two apart.
    proto = rec.get("protocol")
    if isinstance(proto, dict):
        _str(issues, f"{key}.protocol", proto.get("ref"), "ref", required=True)
        _str(issues, f"{key}.protocol", proto.get("version"), "version", required=True)
    elif not rec.get("no_protocol_reason"):
        _err(issues, key, "protocol: {ref, version} is required, or `no_protocol_reason:` "
                          "must say why this investigation has no protocol of ours")

    # THE EDGE THE LAYER DESCRIBED AND DID NOT HAVE. The module docstring says
    # "a release names its study", and nothing implemented it — so a plan and
    # the report of it were two unconnected files and no reader arriving at
    # either could reach the other. Same shape as `protocol:`, and the same
    # reason for the escape hatch: a secondary analysis of somebody else's
    # published data genuinely has no plan of ours, and "nobody wrote one"
    # is a different answer that has to stay sayable.
    st = rec.get("study")
    if isinstance(st, dict):
        _str(issues, f"{key}.study", st.get("ref"), "ref", required=True)
        _str(issues, f"{key}.study", st.get("version"), "version", required=True)
    elif not rec.get("no_study_reason"):
        _err(issues, key, "study: {ref, version} is required, naming the plan this "
                          "release reports — or `no_study_reason:` must say why there "
                          "was none. Silence makes an unplanned investigation "
                          "indistinguishable from a planned one nobody linked")

    _validate_datasets(rec.get("datasets"), key, issues)
    _validate_analyses(rec.get("analyses"), key, issues, rec.get("datasets"))
    _validate_evidence_refs(rec.get("evidence"), key, issues)
    _validate_artifacts(rec.get("artifacts"), key, issues)

    # Interpretation is what the authors think it means, and is kept apart
    # from the claim it might support: the claim is a durable object with its
    # own page and its own evidence from elsewhere, and a release that
    # restated it would be a second copy nobody could reconcile. The edge from
    # this release's evidence to a claim lives on the observation's
    # `appears_in`, in one place, with a direction.
    _str(issues, key, rec.get("interpretation"), "interpretation", required=True)
    _list_of_str(issues, key, rec.get("limitations"), "limitations", required=True)
    if isinstance(rec.get("limitations"), list) and not rec["limitations"]:
        _err(issues, key, "limitations is empty — a release with no limitations is a "
                          "claim about the research, and an implausible one")
    _str(issues, key, rec.get("funding"), "funding", required=True)
    _str(issues, key, rec.get("conflicts"), "conflicts", required=True)
    _validate_provenance(rec.get("provenance"), key, issues, authors=True)
    return issues


def _published_results_problems(d) -> list[str]:
    """What keeps a dataset from being published group results ([] when it is).

    See PUBLISHED_RESULTS_KEYS. Read twice: to report a block that is wrong,
    and to decide whether an analysis may rest on it."""
    block = d.get("published_group_results") if isinstance(d, dict) else None
    if not isinstance(block, dict):
        return ["must be a mapping with individual_records, article_column, "
                "place_column and ai_reading"]
    out = []
    if d.get("identifiability") != "aggregate":
        out.append(f"the dataset's identifiability is {d.get('identifiability')!r}; only "
                   f"'aggregate' (results of groups) can be published group results")
    if block.get("individual_records") is not False:
        out.append("individual_records must be false: a table holding a result of one "
                   "person needs the ordinary basis for AI processing")
    for f in ("article_column", "place_column", "ai_reading"):
        if not isinstance(block.get(f), str) or not block[f].strip():
            out.append(f"{f} is required")
    if block.get("article_column") and block.get("article_column") == block.get("place_column"):
        out.append("article_column and place_column name the same column; every row "
                   "needs both the article and the place in it")
    for f in sorted(set(block) - PUBLISHED_RESULTS_KEYS, key=str):
        out.append(f"unknown field {f!r}")
    return out


def _validate_datasets(datasets, key, issues):
    """Identifiers, metadata and hashes — never the data.

    A research dataset is Parquet on object storage, or a database, or audio.
    None of that belongs in a git repository of markdown, and copying a
    summary of it here would create a second version of the numbers. What the
    wiki holds is what is needed to FIND the data and to prove that what was
    found is what was analysed: a location, a hash, a grain, and the access
    class it falls under."""
    if datasets is None:
        return
    if not isinstance(datasets, list):
        _err(issues, f"{key}.datasets", "must be a list")
        return
    seen = set()
    for i, d in enumerate(datasets):
        w = f"{key}.datasets[{i}]"
        if not isinstance(d, dict):
            _err(issues, w, "must be a mapping")
            continue
        did = d.get("id")
        _str(issues, w, did, "id", required=True)
        if did in seen:
            _err(issues, w, f"duplicate dataset id {did!r}")
        seen.add(did)
        _str(issues, w, d.get("title"), "title", required=True)
        # The unit of a row. Lazuli's learning-observation pipeline is
        # attempt-grained; a table whose grain nobody wrote down cannot be
        # joined to anything without guessing.
        _str(issues, w, d.get("grain"), "grain", required=True)
        _enum(issues, w, d.get("format"), DATA_FORMATS, "format", required=True)
        _enum(issues, w, d.get("identifiability"), IDENTIFIABILITY,
              "identifiability", required=True)
        _enum(issues, w, d.get("access"), set(ACCESS_CLASSES), "access", required=True)
        if "published_group_results" in d:
            for problem in _published_results_problems(d):
                _err(issues, f"{w}.published_group_results", problem)
        loc = d.get("location")
        if not isinstance(loc, dict):
            _err(issues, w, "location: {kind, ref} is required — where this actually is")
        else:
            _enum(issues, f"{w}.location", loc.get("kind"), LOCATION_KINDS,
                  "kind", required=True)
            if loc.get("kind") != "not-yet-deposited":
                _str(issues, f"{w}.location", loc.get("ref"), "ref", required=True)
        # The hash is what makes the reference reproducible rather than
        # aspirational: without it, "the dataset at this URL" names whatever
        # is at that URL today.
        sha = d.get("sha256")
        if sha is None:
            if loc is not None and isinstance(loc, dict) \
                    and loc.get("kind") != "not-yet-deposited":
                _err(issues, w, "sha256 is required for a deposited dataset — a location "
                                "without a hash names whatever is there today")
        elif not SHA256_RE.match(str(sha)):
            _err(issues, w, f"sha256 {sha!r} is not 64 lowercase hex characters")
        for parent in d.get("derived_from") or []:
            if parent not in seen and parent not in {x.get("id") for x in datasets
                                                     if isinstance(x, dict)}:
                _err(issues, w, f"derived_from {parent!r} names no dataset in this release")


def _validate_analyses(analyses, key, issues, datasets):
    """Code, commit, environment, inputs. The reproducibility half."""
    if analyses is None:
        return
    if not isinstance(analyses, list):
        _err(issues, f"{key}.analyses", "must be a list")
        return
    dataset_ids = {d.get("id") for d in (datasets or []) if isinstance(d, dict)}
    seen = set()
    for i, a in enumerate(analyses):
        w = f"{key}.analyses[{i}]"
        if not isinstance(a, dict):
            _err(issues, w, "must be a mapping")
            continue
        aid = a.get("id")
        _str(issues, w, aid, "id", required=True)
        if aid in seen:
            _err(issues, w, f"duplicate analysis id {aid!r}")
        seen.add(aid)
        _str(issues, w, a.get("title"), "title", required=True)
        code = a.get("code")
        if not isinstance(code, dict):
            _err(issues, w, "code: {repo, commit, path} is required")
        else:
            cw = f"{w}.code"
            _str(issues, cw, code.get("repo"), "repo", required=True)
            # A branch or a tag moves. A commit is the analysis that ran.
            _str(issues, cw, code.get("commit"), "commit", required=True)
            _str(issues, cw, code.get("path"), "path", required=True)
        env = a.get("environment")
        if not isinstance(env, dict):
            _err(issues, w, "environment: is required — the same code on a different "
                            "stack is a different analysis")
        else:
            _str(issues, f"{w}.environment", env.get("detail"), "detail", required=True)
        inputs = a.get("inputs")
        if not isinstance(inputs, list) or not inputs:
            _err(issues, w, "inputs: at least one dataset id is required")
        else:
            for dep in inputs:
                if dep not in dataset_ids:
                    _err(issues, w, f"input {dep!r} names no dataset in this release")
        # Optional — plenty of analyses read data and emit a number. But an
        # analysis that DOES declare what it produced has to declare it the way
        # it declares what it consumed, or the two halves of the data lineage
        # are written in different languages and nothing can walk it. A file
        # path is the tempting wrong answer: it names where a result was
        # written, not what the result is, and the next analysis downstream
        # cannot cite it.
        outputs = a.get("outputs")
        if outputs is not None:
            if not isinstance(outputs, list):
                _err(issues, w, "outputs: must be a list of dataset ids this release "
                                "declares (a file path belongs in artifacts:)")
            else:
                for dep in outputs:
                    if dep not in dataset_ids:
                        _err(issues, w, f"output {dep!r} names no dataset in this release "
                                        f"(a file path belongs in artifacts:)")
        # Read by check_release_against_protocol against the protocol's
        # consent disclosure. Tri-state, because "nobody recorded whether a
        # model touched this" is not "no model touched it".
        _bool(issues, w, a.get("ai_processing"), "ai_processing",
              required=True, allow_tristate=True)

        # DECLARED IN ADVANCE, OR NOT. The single most important bit about an
        # analysis, and the one a paper conventionally leaves the reader to
        # infer from the order of its sections. Required, never defaulted: an
        # absent value would make "nobody said" indistinguishable from "this was
        # planned", and the whole plan/report split exists to keep those apart.
        # `false` is an ordinary, honest value — a reviewer's question answered
        # after the fact is good practice, and what would not be is that
        # analysis appearing with nothing to say it arrived late.
        _bool(issues, w, a.get("prespecified"), "prespecified", required=True)

        # Which declared endpoint this analysis reports, when it reports one.
        # OPTIONAL, and the first draft of `--deviations` is why it exists: that
        # version matched endpoint names against analysis titles by word overlap
        # and immediately reported a `Course completion` endpoint as unreported
        # on a release that reports it through `evidence:`. A fuzzy join that is
        # wrong is worse than no join, because the output looks like a finding.
        # Same discipline as an observation's `analysis_ref`: declared, resolved,
        # or absent — never inferred.
        #
        # A LIST, because one analysis routinely answers more than one endpoint:
        # `retention-model` in the spaced-review fixture produces both the
        # retention observation and the completion null, which are two declared
        # endpoints. A singular field would have forced a choice between them and
        # reported the loser as unreported.
        _list_of_str(issues, w, a.get("endpoint_refs"), "endpoint_refs")


EVIDENCE_REF_RE = re.compile(r"^([a-z0-9][a-z0-9-]*)/([^\s/]+)$")


def _validate_evidence_refs(evidence, key, issues):
    """Shape only. Resolution against observations/ happens in validate_all,
    which has both stores loaded and can check the back-reference too."""
    if evidence is None:
        return
    if not isinstance(evidence, list):
        _err(issues, f"{key}.evidence", "must be a list")
        return
    for i, e in enumerate(evidence):
        w = f"{key}.evidence[{i}]"
        if not isinstance(e, dict):
            _err(issues, w, "must be a mapping with `ref`")
            continue
        ref = e.get("ref")
        _str(issues, w, ref, "ref", required=True)
        if ref and not EVIDENCE_REF_RE.match(str(ref)):
            _err(issues, w, f"ref {ref!r} must be '<study-key>/<observation-id>', naming "
                            f"a record in observations/")


def _validate_artifacts(artifacts, key, issues):
    """A PDF, a notebook, a dashboard, a conference talk — RENDERINGS of this
    release, listed as such. None of them is the release, and the schema is
    deliberately indifferent to which of them exist."""
    if artifacts is None:
        return
    if not isinstance(artifacts, list):
        _err(issues, f"{key}.artifacts", "must be a list")
        return
    for i, a in enumerate(artifacts):
        w = f"{key}.artifacts[{i}]"
        if not isinstance(a, dict):
            _err(issues, w, "must be a mapping")
            continue
        _str(issues, w, a.get("id"), "id", required=True)
        _str(issues, w, a.get("kind"), "kind", required=True)
        loc = a.get("location")
        if not isinstance(loc, dict):
            _err(issues, w, "location: {kind, ref} is required")
        else:
            _enum(issues, f"{w}.location", loc.get("kind"), LOCATION_KINDS,
                  "kind", required=True)


# ------------------------------------------------------------------ review

def validate_review(rec, rid) -> list:
    issues: list = []
    key = f"reviews/{rid}"
    if not isinstance(rec, dict):
        return [f"{key}: file does not contain a YAML mapping"]
    if rec.get("schema_version") != SCHEMA_VERSION:
        _err(issues, key, f"schema_version is {rec.get('schema_version')!r}; "
                          f"this reader understands {SCHEMA_VERSION}")

    r = rec.get("review")
    if not isinstance(r, dict):
        _err(issues, key, "review: block is required")
        return issues
    if r.get("id") != rid:
        _err(issues, key, f"id is {r.get('id')!r} but the filename says {rid!r}")
    _date(issues, key, r.get("created_at"), "created_at", required=True)
    _enum(issues, key, r.get("review_type"), REVIEW_TYPES, "review_type", required=True)

    target = r.get("target")
    if not isinstance(target, dict):
        _err(issues, key, "target: block is required")
    else:
        tw = f"{key}.target"
        _enum(issues, tw, target.get("kind"), TARGET_KINDS, "kind", required=True)
        _str(issues, tw, target.get("ref"), "ref", required=True)
        # A review of release 1.0.0 stays a review OF 1.0.0 after 1.1.0 ships.
        # Without the version a review silently re-points at work its author
        # never read, which is the opposite of what this layer is for.
        if target.get("kind") in ("release", "protocol"):
            _str(issues, tw, target.get("version"), "version", required=True)

    # One sentence saying what the contribution asserts, kept apart from the
    # argument for it. An agent reading a hundred reviews reads assertions.
    _str(issues, key, r.get("assertion"), "assertion", required=True)
    _str(issues, key, r.get("rationale"), "rationale", required=True)

    author = r.get("author")
    if not isinstance(author, dict):
        _err(issues, key, "author: block is required")
    else:
        aw = f"{key}.author"
        # A STABLE contributor id, so that a future system can derive a
        # contribution history from the graph — eleven concerns later confirmed
        # by an issue, two not supported, four reproducible reanalyses. It has
        # to be derivable, which means the edges have to be there; it must not
        # be stored, which is why FORBIDDEN_REVIEW_FIELDS refuses `reputation`.
        _str(issues, aw, author.get("id"), "id", required=True)
        # Claimed, never verified here. No institution, rank, degree or
        # publication history is required, requested or permitted to gate
        # whether this contribution exists.
        _enum(issues, aw, author.get("identity_state"), IDENTITY_STATES, "identity_state")
        basis = author.get("basis")
        if not isinstance(basis, list) or not basis:
            _err(issues, aw, "basis: at least one is required — what GROUNDS this "
                             "contribution, which is a property of the contribution "
                             "and not of the contributor")
        else:
            for b in basis:
                _enum(issues, aw, b, CONTRIBUTION_BASES, "basis entry")

    _validate_assessment(r.get("assessment"), key, issues)
    _validate_moderation(r.get("moderation"), key, issues)

    # The refusals, by name. See FORBIDDEN_REVIEW_FIELDS.
    for field, why in FORBIDDEN_REVIEW_FIELDS.items():
        if field in r:
            _err(issues, key, f"`{field}` is not a field of a review: {why}")

    # Which issue(s) this review is an instance of. The aggregation edge may be
    # written from either end — a reviewer may know they are piling onto a
    # known problem, or a later process may notice they were. Both ends are
    # checked against each other in validate_all.
    for i, ref in enumerate(r.get("issues") or []):
        _str(issues, f"{key}.issues[{i}]", ref, "issue ref", required=True)

    for i, e in enumerate(r.get("evidence") or []):
        w = f"{key}.evidence[{i}]"
        if not isinstance(e, dict):
            _err(issues, w, "must be a mapping with kind and ref")
            continue
        _enum(issues, w, e.get("kind"), TARGET_KINDS | {"external"}, "kind", required=True)
        _str(issues, w, e.get("ref"), "ref", required=True)

    # The one permitted self-edit. Everything else — a changed mind, an
    # answer, an agreement — is a NEW review, because a thread of assertions
    # each of which is attributable is the record this layer wants, and an
    # editable one is not.
    wd = r.get("withdrawn")
    if wd is not None:
        if not isinstance(wd, dict):
            _err(issues, key, "withdrawn must be a mapping {at, reason}")
        else:
            _date(issues, f"{key}.withdrawn", wd.get("at"), "at", required=True)
            _str(issues, f"{key}.withdrawn", wd.get("reason"), "reason", required=True)
    return issues


def _validate_assessment(block, key, issues):
    """Form, not favour.

    Every field here is something a machine can check by looking at the object
    and the graph: is it attached to a real target, does it reason, does it
    cite anything that exists, has anyone independently reproduced it, is it
    the same point somebody already made. A future prominence calculation can
    read these. None of them records whether anybody agreed.

    Tri-state on purpose: `unassessed` says nobody has evaluated this, which is
    not the same as evaluating it as false — the same distinction the rest of
    this repo draws between an absent field and a recorded negative."""
    if block is None:
        return
    if not isinstance(block, dict):
        _err(issues, f"{key}.assessment", "must be a mapping")
        return
    where = f"{key}.assessment"
    for f in ASSESSMENT_FIELDS:
        v = block.get(f)
        if v is not None and v not in (True, False, "unassessed"):
            _err(issues, where, f"{f} is {v!r}; expected true, false or 'unassessed'")
    # Not a score and not a merge: naming the earlier contribution keeps the
    # duplicate in the record with its own author and date, which is what
    # protects attribution for whoever said it first.
    dup = block.get("duplicate_of")
    if dup is not None and not isinstance(dup, str):
        _err(issues, where, "duplicate_of must be a review id, or absent")
    for f in block:
        if f not in (*ASSESSMENT_FIELDS, "duplicate_of", "assessed_by", "assessed_at",
                     "note"):
            _err(issues, where, f"{f!r} is not an assessment field; the block records "
                                f"checkable properties of form, and adding one that "
                                f"records reception is how form becomes popularity")


def _validate_moderation(block, key, issues):
    """A list, because a moderation history must not be overwritable.

    Content never disappears without a durable explanation: `withheld` changes
    prominence, not existence, and the reason, the policy it was taken under,
    the mechanism and the appeal state stay attached. There is deliberately no
    reason code meaning "wrong" or "disagrees with the authors" — see
    MODERATION_REASONS — so suppressing a critique on the merits requires
    inventing a code the schema does not have, and fails here.

    Whether ModerationDecision deserves its own object is left open. It does
    not yet: a decision is only ever about one review, so a list on the review
    holds the same information with one fewer file to join."""
    if block is None:
        return
    entries = block if isinstance(block, list) else [block]
    for i, m in enumerate(entries):
        where = f"{key}.moderation[{i}]"
        if not isinstance(m, dict):
            _err(issues, where, "must be a mapping")
            continue
        _enum(issues, where, m.get("state"), MODERATION_STATES, "state", required=True)
        if m.get("state") in ("limited", "withheld"):
            reason = m.get("reason")
            if not isinstance(reason, dict):
                _err(issues, where, "a limited or withheld review must carry "
                                    "reason: {code, policy} — content does not lose "
                                    "prominence without a durable explanation")
            else:
                _enum(issues, f"{where}.reason", reason.get("code"), MODERATION_REASONS,
                      "code", required=True)
                # The rule it was taken under, so the decision can be argued with.
                _str(issues, f"{where}.reason", reason.get("policy"), "policy", required=True)
            decision = m.get("decision")
            if not isinstance(decision, dict):
                _err(issues, where, "decision: {mechanism, at} is required")
            else:
                _enum(issues, f"{where}.decision", decision.get("mechanism"),
                      MODERATION_MECHANISMS, "mechanism", required=True)
                _date(issues, f"{where}.decision", decision.get("at"), "at", required=True)
        appeal = m.get("appeal")
        if isinstance(appeal, dict):
            _enum(issues, f"{where}.appeal", appeal.get("status"), APPEAL_STATES, "status")


# ------------------------------------------------------------------- issue

def validate_issue(rec, iid) -> list:
    """One problem, however many people found it.

    The object that stops open review becoming a hundred repetitive comments.
    Without it, eighteen people independently noticing the same statistical
    defect produce eighteen unlinked reviews: nothing can tell that they are
    one problem, prominence has to be computed from volume, and the person who
    said it first is indistinguishable from the seventeenth. With it, that
    becomes one issue, eighteen independent identifications in the order they
    arrived, whatever analyses support it, whatever reviews dispute it, and one
    author response.

    An issue is NOT an adjudication. `resolution` is an assertion by a named
    author like any other, it never removes the reviews that raised the issue,
    and a review may target the issue after it is resolved."""
    issues: list = []
    key = f"issues/{iid}"
    if not isinstance(rec, dict):
        return [f"{key}: file does not contain a YAML mapping"]
    if rec.get("schema_version") != SCHEMA_VERSION:
        _err(issues, key, f"schema_version is {rec.get('schema_version')!r}; "
                          f"this reader understands {SCHEMA_VERSION}")
    i = rec.get("issue")
    if not isinstance(i, dict):
        _err(issues, key, "issue: block is required")
        return issues
    if i.get("id") != iid:
        _err(issues, key, f"id is {i.get('id')!r} but the filename says {iid!r}")
    _date(issues, key, i.get("created_at"), "created_at", required=True)
    _enum(issues, key, i.get("category"), ISSUE_CATEGORIES, "category", required=True)
    _str(issues, key, i.get("summary"), "summary", required=True)
    _enum(issues, key, i.get("state"), ISSUE_STATES, "state", required=True)

    target = i.get("target")
    if not isinstance(target, dict):
        _err(issues, key, "target: block is required — an issue attaches to a clearly "
                          "identified object, not to a conversation")
    else:
        _enum(issues, f"{key}.target", target.get("kind"), TARGET_KINDS, "kind", required=True)
        _str(issues, f"{key}.target", target.get("ref"), "ref", required=True)
        if target.get("kind") in ("release", "protocol"):
            _str(issues, f"{key}.target", target.get("version"), "version", required=True)

    # Ordered by first appearance and append-only: the first entry is the first
    # person to identify the problem, and that attribution is the thing a
    # merge-into-one-thread would destroy.
    raised = i.get("raised_by")
    if not isinstance(raised, list) or not raised:
        _err(issues, key, "raised_by: at least one review is required — an issue nobody "
                          "raised has no provenance")
    for field in ("raised_by", "supporting", "disputing", "response"):
        v = i.get(field)
        if v is not None and not isinstance(v, list):
            _err(issues, key, f"{field} must be a list of refs")

    res = i.get("resolution")
    if i.get("state") == "resolved":
        if not isinstance(res, dict):
            _err(issues, key, "state is 'resolved' but there is no resolution: block — "
                              "a criticism must not be able to stop being visible without "
                              "a durable statement of what happened to it")
        else:
            rw = f"{key}.resolution"
            _enum(issues, rw, res.get("outcome"), RESOLUTION_OUTCOMES, "outcome", required=True)
            _str(issues, rw, res.get("explanation"), "explanation", required=True)
            # Who asserts this. A resolution is a position, not a verdict, and
            # an unattributed one reads as the platform having decided.
            _str(issues, rw, res.get("decided_by"), "decided_by", required=True)
            _date(issues, rw, res.get("at"), "at", required=True)
    elif res is not None and not isinstance(res, dict):
        _err(issues, key, "resolution must be a mapping")

    for field, why in FORBIDDEN_REVIEW_FIELDS.items():
        if field in i:
            _err(issues, key, f"`{field}` is not a field of an issue: {why}")
    return issues


# --------------------------------------------------------- the cross-checks

def _licence_basis_holds(protocol) -> bool:
    """Whether a protocol carries a COMPLETE instrument basis — `licence` or
    `terms-of-use`, which are guarded identically (see INSTRUMENT_BASES).

    Every condition is re-checked here rather than trusting that the protocol
    validated, because this runs over a loaded record and a half-written basis
    must never read as a whole one. Silent on failure by design — the protocol
    validator is what explains which condition is unmet."""
    consent = (protocol or {}).get("consent") or {}
    field = INSTRUMENT_BASES.get(consent.get("basis"))
    if field is None:
        return False
    lic = consent.get(field)
    if not isinstance(lic, dict) or not all(
            isinstance(lic.get(f), str) and lic.get(f).strip() for f in ("id", "ref", "holder")):
        return False
    caveats = consent.get("secondary_use_caveats")
    if not isinstance(caveats, list) or not [c for c in caveats if isinstance(c, str) and c.strip()]:
        return False
    if consent.get("ai_processing_disclosed") != "not-applicable":
        return False
    if consent.get("required") is not False:
        return False
    # CONDITION 5. The relaxation is a claim about ALL the data a release
    # analyses, and a protocol whose sources are governed differently has not
    # made that claim — it has made it about one of them. Without this, a
    # single licensed corpus would buy the relaxation for every other source
    # in the protocol, including ones held under arrangements that forbid it.
    if consent.get("sources_uniformly_governed") is not True:
        return False
    data = (protocol or {}).get("data") or {}
    ident = data.get("identifiability") if isinstance(data.get("identifiability"), dict) else {}
    return ident.get("collected") in LICENCE_IDENTIFIABILITY


def check_release_against_protocol(rel, rel_key, protocol, issues):
    """The arrow the whole protocol object exists for.

    A protocol written as prose can only be read. Written as configuration it
    can be CHECKED, and these are the two checks that a real release would
    most want caught before rather than after publication. Both are narrow on
    purpose: this is an enforcement DEMONSTRATION, not a policy engine, and a
    rule that fires on a case nobody has met yet is a rule nobody can trust."""
    data = (protocol or {}).get("data") or {}
    ident = data.get("identifiability") or {}
    consent = (protocol or {}).get("consent") or {}

    for i, d in enumerate(rel.get("datasets") or []):
        if not isinstance(d, dict):
            continue
        w = f"{rel_key}.datasets[{i}]"
        cls, got = d.get("access"), d.get("identifiability")
        ceiling_field = ACCESS_CEILING.get(cls)
        ceiling = ident.get(ceiling_field) if ceiling_field else None
        if got in IDENTIFIABILITY and ceiling in IDENTIFIABILITY \
                and IDENTIFIABILITY.index(got) < IDENTIFIABILITY.index(ceiling):
            _err(issues, w, f"dataset is {got!r} at access class {cls!r}, but the protocol "
                            f"permits at most {ceiling!r} there "
                            f"(data.identifiability.{ceiling_field})")

    # AI PROCESSING NEEDS A BASIS — either a disclosure to the people in the
    # data, or a licence that the depositor granted over data they had already
    # de-identified and published. Two paths, because a knowledge base reasons
    # mostly over other people's data and only the second path exists there.
    #
    # `_licence_basis_holds` is deliberately strict about what counts, and its
    # identifiability condition means a protocol governing identified or
    # pseudonymised records cannot take the second path at all.
    #
    # A THIRD CASE, which is neither path: an analysis whose inputs contain no
    # participants at all. A model summarising authored capability statements,
    # or run over simulated records, has used AI and engaged no disclosure
    # question — there is nobody whose disclosure could be at issue. Keyed off
    # the datasets' own `identifiability`, so claiming it requires having
    # already claimed the data has no participants, which is checkable and
    # which a reviewer looking at a learner corpus would catch. Raised by
    # `learning-graph-budget-2026`, whose generation-stability analysis runs a
    # model over 18 human-AUTHORED graphs.
    licence_basis = _licence_basis_holds(protocol)
    by_id = {d.get("id"): d for d in (rel.get("datasets") or []) if isinstance(d, dict)}
    for i, a in enumerate(rel.get("analyses") or []):
        if not isinstance(a, dict) or a.get("ai_processing") is not True:
            continue
        if consent.get("ai_processing_disclosed") is True or licence_basis:
            continue
        inputs = [by_id.get(x) for x in (a.get("inputs") or [])]
        # A FOURTH CASE: figures for groups, taken from published articles. See
        # PUBLISHED_RESULTS_KEYS. Every input has to be one of the two kinds: one
        # table of learners' records among them and the ordinary rule applies.
        if inputs and all(isinstance(d, dict)
                          and (d.get("identifiability") == "not-applicable"
                               or not _published_results_problems(d))
                          for d in inputs):
            continue
        if consent.get("basis") in INSTRUMENT_BASES:
            # They reached for the licence path and it did not hold. Say which
            # condition failed rather than repeating the generic message: the
            # protocol's own errors name it, and pointing there is the fix.
            _err(issues, f"{rel_key}.analyses[{i}]",
                 f"analysis declares ai_processing: true and the protocol claims "
                 f"`consent.basis: {consent.get('basis')}`, but that basis does not "
                 f"hold — see the protocol's own errors for which of the instrument "
                 f"conditions is unmet (the instrument block, secondary_use_caveats, "
                 f"ai_processing_disclosed: not-applicable, required: false, "
                 f"de-identified collected data, or sources_uniformly_governed)")
            continue
        _err(issues, f"{rel_key}.analyses[{i}]",
             f"analysis declares ai_processing: true, but the protocol's consent "
             f"records ai_processing_disclosed: "
             f"{consent.get('ai_processing_disclosed')!r}"
             + ("" if consent.get("basis") else
                ". If this data was collected by somebody else and published under "
                "an open licence, the protocol may be able to say so instead: see "
                "`consent.basis` in research/SCHEMA.md"))

    # AN INSTRUMENT THAT FORBIDS REDISTRIBUTION IS NOT A NOTE. `permitted_uses`
    # has always carried `secondary-research-by-others`, and nothing read it —
    # so a protocol could say "we may not pass this data on" while a release
    # under it declared a dataset at `access: published`, and both validated.
    #
    # The distinction the vocabulary already draws is exactly right and worth
    # keeping visible: the corpora this layer was built on are CC-BY, where
    # publication and redistribution travel together, and an instrument can
    # perfectly well permit the first and forbid the second. A competition's
    # data rules typically do: analyse it, publish what you found, do not pass
    # on the rows. Under such an instrument `access: published` is a breach
    # rather than a rudeness, which is why it belongs in CI and not in a note
    # somebody has to remember to read.
    #
    # `raw` and `derived` are untouched. Holding data and republishing it are
    # different acts, and only the second is what the undertaking forbids.
    if isinstance(uses_block := consent.get("permitted_uses"), dict) \
            and uses_block.get("secondary-research-by-others") == "prohibited":
        for i, d in enumerate(rel.get("datasets") or []):
            if isinstance(d, dict) and d.get("access") == "published":
                _err(issues, f"{rel_key}.datasets[{i}]",
                     f"dataset {d.get('id')!r} is at `access: published`, but the "
                     f"protocol records `permitted_uses: "
                     f"{{secondary-research-by-others: prohibited}}` — the instrument "
                     f"this data reached us under does not allow passing it on. "
                     f"`derived` describes something held and analysed here; "
                     f"`published` claims it has been released for others")

    # A RELEASE IS A PUBLICATION. So naming a protocol that does not permit
    # research publication is not a paperwork problem, it is the release saying
    # it may not exist.
    #
    # This is the check the first real protocol needed on the day it was
    # scoped: platform telemetry collected under terms of service, with no
    # research consent step, is legitimately usable to validate a pipeline and
    # is NOT publishable as research. Without this, a release could draw on it
    # and every other check would pass.
    #
    # `unspecified` and absent both fail, and are reported differently, because
    # "we decided not to" and "nobody has decided" are different states and the
    # second is the one that gets fixed by asking somebody.
    uses = consent.get("permitted_uses")
    state = uses.get("research-publication") if isinstance(uses, dict) else None
    if state != "permitted":
        shown = repr(state) if state else "not stated (so: unspecified)"
        why = ("Publication is prohibited under this protocol."
               if state == "prohibited" else
               "Nobody has established that these data may be published as research; "
               "that has to be settled in the protocol, not here.")
        _err(issues, rel_key,
             f"this release publishes findings, but its protocol's consent records "
             f"permitted_uses['research-publication'] as {shown}. {why}")



# ------------------------------------------- optional protocol extensions
#
# Each is validated ONLY IF PRESENT. See the note beside SPECIAL_POPULATIONS
# for why none of them may be required.


def _validate_special_populations(block, where, issues):
    """The four classes BRANY requires an explicit position on."""
    if block is None:
        return
    if not isinstance(block, dict):
        _err(issues, where, "special_populations must be a mapping of class to "
                            f"{' | '.join(sorted(POPULATION_STANCE))}; classes: "
                            f"{', '.join(sorted(SPECIAL_POPULATIONS))}")
        return
    for cls, stance in block.items():
        if cls not in SPECIAL_POPULATIONS:
            _err(issues, where, f"{cls!r} is not a special population class; expected "
                                f"one of {', '.join(sorted(SPECIAL_POPULATIONS))}")
        _enum(issues, where, stance, POPULATION_STANCE, cls, required=True)


def _validate_consent_process(block, where, issues):
    """The mechanics: where, when, by whom, recorded how, in what languages."""
    if block is None:
        return
    w = f"{where}.process"
    if not isinstance(block, dict):
        _err(issues, where, "process must be a mapping")
        return
    _enum(issues, w, block.get("documentation"), CONSENT_DOCUMENTATION,
          "documentation", required=True)
    _str(issues, w, block.get("location"), "location")
    _str(issues, w, block.get("timing"), "timing")
    _str(issues, w, block.get("obtained_by"), "obtained_by")
    _str(issues, w, block.get("waiting_period"), "waiting_period")
    _list_of_str(issues, w, block.get("languages"), "languages")
    _list_of_str(issues, w, block.get("comprehension_measures"),
                 "comprehension_measures")
    _list_of_str(issues, w, block.get("coercion_safeguards"), "coercion_safeguards")


def _validate_consent_waiver(block, where, issues):
    """A waiver as five checkable criteria rather than a paragraph.

    `identifiable_required` is the one that only applies when the research uses
    identifiable information, so it is tri-state: `not-applicable` is a real
    answer here and `unspecified` is not the same as `false`."""
    if block is None:
        return
    w = f"{where}.waiver"
    if not isinstance(block, dict):
        _err(issues, where, "waiver must be a mapping")
        return
    kind = block.get("kind")
    _enum(issues, w, kind, WAIVER_KINDS, "kind", required=True)
    if kind in (None, "none"):
        return
    just = block.get("justification")
    if not isinstance(just, dict):
        _err(issues, w, "justification is required for any waiver other than `none` — "
                        "a waiver asserted without its criteria is the regulatory "
                        f"question skipped. Criteria: {', '.join(WAIVER_CRITERIA)}")
        return
    jw = f"{w}.justification"
    for crit in WAIVER_CRITERIA:
        entry = just.get(crit)
        if entry is None:
            _err(issues, jw, f"{crit} is required: each criterion needs a stated "
                             f"position, because an unstated one reads as satisfied")
            continue
        if not isinstance(entry, dict):
            _err(issues, jw, f"{crit} must be a mapping {{met, rationale}}")
            continue
        _bool(issues, f"{jw}.{crit}", entry.get("met"), "met", required=True,
              allow_tristate=True)
        # A criterion asserted without a reason is the paragraph again, one
        # field at a time.
        _str(issues, f"{jw}.{crit}", entry.get("rationale"), "rationale", required=True)


def _validate_consent_minors(block, where, issues):
    """Everything the four consent instruments need once a subject is a child.

    This is the largest cluster BRANY's template asks for and the schema had
    none of it. `reconsent_on_majority` exists because their teen-parent form
    carries a section for subjects who turn 18 mid-study — a time-dependent
    transition a filed document cannot notice and a running system can."""
    if block is None:
        return
    w = f"{where}.minors"
    if not isinstance(block, dict):
        _err(issues, where, "minors must be a mapping")
        return
    # Age alone decides nothing without the jurisdiction that sets it — the
    # same reasoning as participants.age_assurance.jurisdiction.
    if block.get("age_of_majority") is not None:
        v = block.get("age_of_majority")
        if not isinstance(v, int) or isinstance(v, bool):
            _err(issues, w, "age_of_majority must be an integer number of years")
    _str(issues, w, block.get("jurisdiction"), "jurisdiction", required=True)
    _enum(issues, w, block.get("parental_permission"), PARENTAL_PERMISSION,
          "parental_permission", required=True)
    _enum(issues, w, block.get("assent"), ASSENT_SCOPE, "assent", required=True)
    _enum(issues, w, block.get("assent_documentation"), ASSENT_DOCUMENTATION,
          "assent_documentation", required=True)
    _bool(issues, w, block.get("reconsent_on_majority"), "reconsent_on_majority",
          required=True, allow_tristate=True)
    if block.get("assent") == "some":
        _str(issues, w, block.get("assent_scope_detail"), "assent_scope_detail",
             required=True)


def _validate_subject_privacy(block, where, issues):
    """BRANY section 15, which is NOT data confidentiality.

    Their template is explicit that this covers intrusiveness — how subjects
    are approached and how the team is permitted to reach information about
    them. Reusing the storage fields for it would answer a different question."""
    if block is None:
        return
    w = f"{where}.subject_privacy"
    if not isinstance(block, dict):
        _err(issues, where, "subject_privacy must be a mapping")
        return
    _str(issues, w, block.get("approach"), "approach", required=True)
    _list_of_str(issues, w, block.get("intrusiveness_measures"),
                 "intrusiveness_measures")
    # How the team is entitled to reach each source — a social-media account is
    # the template's own example, and "it was public" is not an entitlement.
    _list_of_str(issues, w, block.get("information_sources"), "information_sources")


def _validate_sites(block, key, issues):
    if block is None:
        return
    where = f"{key}.sites"
    if not isinstance(block, list):
        _err(issues, key, "sites must be a list (empty means single-site)")
        return
    for i, site in enumerate(block):
        w = f"{where}[{i}]"
        if not isinstance(site, dict):
            _err(issues, w, "must be a mapping with name and role")
            continue
        _str(issues, w, site.get("name"), "name", required=True)
        _str(issues, w, site.get("role"), "role", required=True)
        _list_of_str(issues, w, site.get("approvals"), "approvals")


def _validate_risk_dimensions(entry, w, issues):
    """BRANY asks for probability, magnitude, duration and reversibility per
    risk. Optional, because the existing records predate them."""
    for field in ("probability", "magnitude", "duration", "reversibility"):
        if entry.get(field) is not None:
            _str(issues, w, entry.get(field), field)


# --------------------------------------------------------------- the study
#
# WHY THIS IS NOT A RELEASE, which is the decision the rest of the object
# follows from. A release IS a publication — the layer already refuses one
# whose protocol does not carry `permitted_uses['research-publication'] ==
# permitted`. A plan is not a publication. Folding the two together would force
# one of two bad outcomes: planning a study becomes impossible wherever
# publication is prohibited, which is exactly the internal pipeline-validation
# case the first real protocol describes; or the publication gate is weakened
# to let plans through, which is the check the layer exists to enforce. So:
#
#     Protocol ──> Study ──> Research Release ──> Evidence ──> Claim
#
# A study names its protocol and a release names its study. It is also the
# object an IRB actually reviews: they review a plan, not a publication.


def validate_study(rec, sid, version) -> list:
    issues: list = []
    key = f"studies/{sid}/{version}"
    if not isinstance(rec, dict):
        return [f"{key}: file does not contain a YAML mapping"]
    if rec.get("schema_version") != SCHEMA_VERSION:
        _err(issues, key, f"schema_version is {rec.get('schema_version')!r}; "
                          f"this reader understands {SCHEMA_VERSION}")

    st = rec.get("study")
    if not isinstance(st, dict):
        _err(issues, key, "study: block is required")
        st = {}
    _validate_identity(st, key, sid, version, issues, STUDY_DIR)
    _str(issues, key, st.get("title"), "study.title", required=True)
    _enum(issues, key, st.get("status"), STUDY_STATES, "study.status", required=True)
    _date(issues, key, st.get("effective_from"), "study.effective_from", required=True)
    # Sections 2 and 3 of the template. Required here and absent from the
    # protocol on purpose: a protocol governs a family of investigations and
    # has no single question to state.
    _str(issues, key, st.get("question"), "study.question", required=True)
    _str(issues, key, st.get("background"), "study.background", required=True)

    proto = rec.get("protocol")
    if not isinstance(proto, dict) or not proto.get("ref") or not proto.get("version"):
        _err(issues, key, "protocol: {ref, version} is required — a plan with no "
                          "governing protocol is the thing this layer exists to "
                          "prevent")

    _validate_study_design(rec.get("design"), key, issues)
    _validate_study_setting(rec.get("setting"), key, issues)
    _validate_study_enrolment(rec.get("enrolment"), key, issues)
    _validate_study_timelines(rec.get("timelines"), key, issues)
    _validate_study_procedures(rec.get("procedures"), key, issues)
    _validate_study_endpoints(rec.get("endpoints"), key, issues)
    _validate_analysis_plan(rec.get("analysis_plan"), key, issues)
    _validate_study_participant_facing(rec, key, issues)
    _validate_conformance(rec.get("conformance"), key, issues)
    _validate_determination(rec.get("determination"), key, issues)
    _validate_provenance(rec.get("provenance"), key, issues, authors=True)
    return issues


def _validate_study_design(block, key, issues):
    where = f"{key}.design"
    if not isinstance(block, dict):
        _err(issues, key, "design: block is required")
        return
    _enum(issues, where, block.get("family"), DESIGN_FAMILIES, "family", required=True)
    _str(issues, where, block.get("detail"), "detail", required=True)
    # Whether people (or classes, or responses) were assigned, and to what.
    _str(issues, where, block.get("allocation"), "allocation")
    pre = block.get("preregistration")
    if not isinstance(pre, dict):
        _err(issues, where, "preregistration: {registered, ...} is required — "
                            "'not registered' is an answer and silence is not")
    else:
        _bool(issues, f"{where}.preregistration", pre.get("registered"),
              "registered", required=True)
        if pre.get("registered") is True:
            _str(issues, f"{where}.preregistration", pre.get("registry"),
                 "registry", required=True)
            _str(issues, f"{where}.preregistration", pre.get("identifier"),
                 "identifier", required=True)


def _validate_study_setting(block, key, issues):
    where = f"{key}.setting"
    if not isinstance(block, dict):
        _err(issues, key, "setting: block is required")
        return
    _str(issues, where, block.get("conducted_where"), "conducted_where", required=True)
    _str(issues, where, block.get("recruitment_sites"), "recruitment_sites",
         required=True)
    _list_of_str(issues, where, block.get("site_specific_requirements"),
                 "site_specific_requirements")
    # Only a lead investigator coordinating other sites needs this, so it is
    # optional and the renderer reports its absence against the site count.
    _list_of_str(issues, where, block.get("multi_site_coordination"),
                 "multi_site_coordination")
    res = block.get("resources")
    if not isinstance(res, dict):
        _err(issues, where, "resources: block is required — BRANY asks who conducts "
                            "the research and with what")
        return
    rw = f"{where}.resources"
    _list_of_str(issues, rw, res.get("staff"), "staff", required=True)
    _str(issues, rw, res.get("investigator_time"), "investigator_time")
    _str(issues, rw, res.get("participant_support"), "participant_support")


def _validate_study_enrolment(block, key, issues):
    where = f"{key}.enrolment"
    if not isinstance(block, dict):
        _err(issues, key, "enrolment: block is required")
        return
    # {value, unit} rather than a bare integer, for the reason the observations
    # layer already established: a count whose unit is implicit is a field
    # doing several jobs, and nothing can read it.
    _validate_count(block.get("planned"), f"{where}.planned", issues, required=True)
    for opt in ("screened", "analysed"):
        if block.get(opt) is not None:
            _validate_count(block.get(opt), f"{where}.{opt}", issues)
    _str(issues, where, block.get("justification"), "justification", required=True)


def _validate_count(block, where, issues, required=False):
    if block is None:
        if required:
            _err(issues, where, "is required as {value, unit}")
        return
    if not isinstance(block, dict):
        _err(issues, where, "must be a mapping {value, unit}")
        return
    v = block.get("value")
    if not isinstance(v, int) or isinstance(v, bool):
        _err(issues, where, "value must be an integer")
    _str(issues, where, block.get("unit"), "unit", required=True)


def _validate_study_timelines(block, key, issues):
    where = f"{key}.timelines"
    if not isinstance(block, dict):
        _err(issues, key, "timelines: block is required")
        return
    _str(issues, where, block.get("participation_duration"),
         "participation_duration", required=True)
    _str(issues, where, block.get("enrolment_period"), "enrolment_period",
         required=True)
    _str(issues, where, block.get("estimated_completion"), "estimated_completion",
         required=True)


def _validate_study_procedures(block, key, issues):
    where = f"{key}.procedures"
    if not isinstance(block, dict):
        _err(issues, key, "procedures: block is required")
        return
    _list_of_str(issues, where, block.get("steps"), "steps", required=True)
    # The surveys, scripts and forms themselves. BRANY asks for them as
    # attachments; naming them is the least a plan can do.
    _list_of_str(issues, where, block.get("instruments"), "instruments",
                 required=True)
    _list_of_str(issues, where, block.get("recruitment_materials"),
                 "recruitment_materials")
    _str(issues, where, block.get("screening"), "screening")
    qual = block.get("data_quality")
    if not isinstance(qual, dict):
        _err(issues, where, "data_quality: block is required")
    else:
        _list_of_str(issues, f"{where}.data_quality", qual.get("procedures"),
                     "procedures", required=True)


def _validate_analysis_plan(block, key, issues):
    """BRANY section 14.1 asks for the analysis plan and the proposed statistical
    tests. That is a prospective statement, so it belongs on the plan — the
    release's `analyses` records what was actually run, and the difference
    between the two is exactly what a reader needs to see."""
    where = f"{key}.analysis_plan"
    if not isinstance(block, dict):
        _err(issues, key, "analysis_plan: block is required — the release's `analyses` "
                          "records what was run, which is not the same statement as "
                          "what was planned")
        return
    _str(issues, where, block.get("approach"), "approach", required=True)
    _list_of_str(issues, where, block.get("tests"), "tests", required=True)
    _str(issues, where, block.get("missing_data"), "missing_data")
    _str(issues, where, block.get("multiplicity"), "multiplicity")


def _validate_study_endpoints(block, key, issues):
    where = f"{key}.endpoints"
    if not isinstance(block, list) or not block:
        _err(issues, key, "endpoints must be a non-empty list — a declared endpoint is "
                          "what separates a plan from a result, and is the distinction "
                          "preregistration exists to police")
        return
    roles = set()
    for i, e in enumerate(block):
        w = f"{where}[{i}]"
        if not isinstance(e, dict):
            _err(issues, w, "must be a mapping with name, role and measure")
            continue
        _str(issues, w, e.get("name"), "name", required=True)
        _enum(issues, w, e.get("role"), ENDPOINT_ROLES, "role", required=True)
        _str(issues, w, e.get("measure"), "measure", required=True)
        _str(issues, w, e.get("timepoint"), "timepoint", required=True)
        _validate_endpoint_prediction(e, w, issues)
        roles.add(e.get("role"))
    if "primary" not in roles:
        _err(issues, where, "no endpoint has role `primary` — a plan with only "
                            "secondary endpoints has not said what it is testing")


def _validate_endpoint_prediction(e, w, issues):
    """WHAT RESULT WOULD COUNT AGAINST THIS, which nothing else here asks.

    `measure` says what will be measured and `analysis_plan.tests` says how it
    will be analysed. Neither says what outcome would falsify the thing being
    tested — and without that, every result can be narrated afterwards as a
    success and the plan is a timestamp on a wish. It is the difference between
    declaring an endpoint and prespecifying a hypothesis.

    Required on a `primary` endpoint, because a plan's primary endpoint IS its
    hypothesis. Optional on `secondary` and `safety`. REFUSED on `exploratory`:
    an endpoint with a prediction is not exploratory, and carrying both is
    precisely how an exploratory result becomes a confirmed one after the fact.
    `role` already carries that distinction, so there is deliberately no second
    confirmatory/exploratory field to disagree with it."""
    role = e.get("role")
    pred = e.get("prespecified_prediction")

    if role == "exploratory":
        if pred is not None:
            _err(issues, w, "`prespecified_prediction` on an endpoint whose role is "
                            "`exploratory`. If there is a prediction the endpoint is not "
                            "exploratory — change the role, or drop the prediction. "
                            "Carrying both is how an exploratory result is reported later "
                            "as though it had been predicted")
        return

    if role == "primary" and pred is None:
        _err(issues, w, "a `primary` endpoint requires `prespecified_prediction: "
                        "{prediction, disconfirming_result}` — the primary endpoint IS "
                        "the hypothesis, and a hypothesis with no result that would "
                        "count against it is not one")
        return
    if pred is None:
        return
    if not isinstance(pred, dict):
        _err(issues, w, "prespecified_prediction must be a mapping "
                        "{prediction, disconfirming_result}")
        return
    pw = f"{w}.prespecified_prediction"
    _str(issues, pw, pred.get("prediction"), "prediction", required=True)
    # The half that does the work. "We expect an improvement" is not falsifiable;
    # "a difference under 3 points, or an interval containing zero" is.
    _str(issues, pw, pred.get("disconfirming_result"), "disconfirming_result",
         required=True)


def _validate_study_participant_facing(rec, key, issues):
    """Sections 19, 20, 21 and 24: what the study is for the person in it."""
    ben = rec.get("benefits")
    if not isinstance(ben, dict):
        _err(issues, key, "benefits: block is required — BRANY requires either a "
                          "stated direct benefit or an explicit statement that there "
                          "is none")
    else:
        _enum(issues, f"{key}.benefits", ben.get("to_participants"), BENEFIT_STATES,
              "to_participants", required=True)
        _str(issues, f"{key}.benefits", ben.get("detail"), "detail", required=True)

    burden = rec.get("participant_burden")
    if not isinstance(burden, dict):
        _err(issues, key, "participant_burden: block is required — costs the SUBJECT "
                          "bears. participants.compensation on the protocol is the "
                          "opposite direction and does not answer it")
    else:
        _enum(issues, f"{key}.participant_burden", burden.get("costs"),
              PARTICIPANT_COST, "costs", required=True)
        _str(issues, f"{key}.participant_burden", burden.get("detail"), "detail",
             required=True)

    sharing = rec.get("results_sharing")
    if not isinstance(sharing, dict):
        _err(issues, key, "results_sharing: block is required")
    else:
        _enum(issues, f"{key}.results_sharing", sharing.get("policy"),
              RESULTS_SHARING, "policy", required=True)
        _str(issues, f"{key}.results_sharing", sharing.get("detail"), "detail",
             required=True)

    # Cannot be defaulted to "not applicable": whether a study was co-designed
    # with the community it concerns is a fact about the study that nothing
    # else in the record reveals.
    community = rec.get("community_involvement")
    if not isinstance(community, dict):
        _err(issues, key, "community_involvement: block is required — no default is "
                          "safe, because nothing else in the record says whether the "
                          "study was co-designed")
    else:
        _bool(issues, f"{key}.community_involvement", community.get("involved"),
              "involved", required=True)
        _str(issues, f"{key}.community_involvement", community.get("detail"),
             "detail", required=True)


def _validate_conformance(block, key, issues):
    """What a MACHINE computed. Optional: a plan exists before it is checked."""
    if block is None:
        return
    where = f"{key}.conformance"
    if not isinstance(block, dict):
        _err(issues, key, "conformance must be a mapping")
        return
    _enum(issues, where, block.get("result"), CONFORMANCE_RESULTS, "result",
          required=True)
    _date(issues, where, block.get("checked_at"), "checked_at", required=True)
    # WHICH RULESET, at WHICH VERSION. Without it a recorded result says
    # nothing: rules change, and a pass against a superseded ruleset is not a
    # pass.
    ruleset = block.get("ruleset")
    if not isinstance(ruleset, dict) or not ruleset.get("ref") \
            or not ruleset.get("version"):
        _err(issues, where, "ruleset: {ref, version} is required — a conformance "
                            "result that does not name the rules it was computed "
                            "against cannot be re-checked or superseded")
    checks = block.get("checks")
    if not isinstance(checks, list):
        _err(issues, where, "checks must be a list of {id, result} entries")
        return
    failed = []
    for i, c in enumerate(checks):
        w = f"{where}.checks[{i}]"
        if not isinstance(c, dict):
            _err(issues, w, "must be a mapping with id and result")
            continue
        _str(issues, w, c.get("id"), "id", required=True)
        _enum(issues, w, c.get("result"), {"pass", "fail", "not-applicable",
                                           "indeterminate"}, "result", required=True)
        if c.get("result") == "fail":
            failed.append(c.get("id"))
            _str(issues, w, c.get("detail"), "detail", required=True)
    # The recorded verdict must agree with the checks it claims to summarise.
    # Nothing else in the record would catch a `conforming` stamped over a
    # failing check, and that is precisely the claim an IRB would be relying on.
    if failed and block.get("result") == "conforming":
        _err(issues, where, f"result is `conforming` but {len(failed)} check(s) "
                            f"failed ({', '.join(str(f) for f in failed)}) — a summary "
                            f"that contradicts its own checks is worse than no summary")


def _validate_determination(block, key, issues):
    """What a PERSON or an IRB decided. Never machine-authored."""
    if block is None:
        return
    where = f"{key}.determination"
    if not isinstance(block, dict):
        _err(issues, key, "determination must be a mapping")
        return
    status = block.get("status")
    _enum(issues, where, status, DETERMINATION_STATES, "status", required=True)
    if status in (None, "not-sought", "pending"):
        return
    # A determination is a position held by somebody. An automated pathway may
    # compute conformance; it may not decide that a study is exempt, and the
    # schema refuses to record one that names nobody.
    _str(issues, where, block.get("authority"), "authority", required=True)
    decided_by = block.get("determined_by")
    _str(issues, where, decided_by, "determined_by", required=True)
    if isinstance(decided_by, str) and not decided_by.startswith("human:") \
            and not decided_by.startswith("org:"):
        _err(issues, where, f"determined_by is {decided_by!r}; a determination is made "
                            f"by a person (`human:<id>`) or a body (`org:<id>`). A "
                            f"machine may record conformance and may never record a "
                            f"determination")
    _date(issues, where, block.get("determined_at"), "determined_at", required=True)
    _str(issues, where, block.get("reference"), "reference")


def check_study_against_protocol(study, key, protocol, issues) -> None:
    """The enforcement arrow, narrowly: protocol as ceiling, study as actual.

    Implemented deliberately few and specific, the same way the release checks
    were. Each one was verified by mutating a fixture until it fired."""
    consent = protocol.get("consent") or {}
    participants = protocol.get("participants") or {}

    # 1. A study may not enrol a population its protocol does not permit.
    permitted = participants.get("special_populations")
    enrolled = (study.get("enrolment") or {}).get("special_populations") or {}
    if not isinstance(enrolled, dict):
        # Shape-checked on the PROTOCOL's participants block since it was
        # written, and never on the study's own enrolment block — so a scalar
        # here reached check 3 below and crashed the whole checker with an
        # AttributeError instead of reporting one field in one file. Found by
        # writing `special_populations: none`, which reads as a perfectly
        # reasonable thing for an author to type.
        _err(issues, key, f"enrolment.special_populations is {enrolled!r}; it must be a "
                          f"mapping of class to included | excluded | not-addressed. A "
                          f"bare `none` cannot say WHICH classes are excluded, and the "
                          f"protocol ceiling is checked per class")
        enrolled = {}
    if isinstance(permitted, dict) and isinstance(enrolled, dict):
        for cls, stance in enrolled.items():
            if stance != "included":
                continue
            allowed = permitted.get(cls)
            if allowed != "included":
                _err(issues, key, f"enrols {cls!r} but its protocol records "
                                  f"{allowed!r} for that class — a protocol is a "
                                  f"ceiling, and `not-addressed` is not permission")

    # 2. Consent required by the protocol cannot be documented as `none`
    #    unless a waiver of documentation is recorded on the protocol.
    process = consent.get("process") or {}
    waiver = consent.get("waiver") or {}
    if consent.get("required") is True and process.get("documentation") == "none" \
            and waiver.get("kind") not in ("documentation", "consent", "alteration"):
        _err(issues, key, "its protocol requires consent and documents it as `none` "
                          "with no waiver recorded — a waiver of documentation is a "
                          "determination, not a default")

    # 3. A study enrolling minors requires the protocol's minors block.
    if enrolled.get("minors") == "included" and not isinstance(
            consent.get("minors"), dict):
        _err(issues, key, "enrols minors but its protocol carries no `consent.minors` "
                          "block — age of majority, parental permission, assent and "
                          "its documentation are unanswered, and every one of them is "
                          "required before a child can be enrolled")


def validate_all() -> list:
    """Every object, plus every join between them and into observations/."""
    protocols, issues = load_protocols()
    releases, rel_errors = load_releases()
    studies, study_errors = load_studies()
    reviews, rev_errors = load_reviews()
    issue_recs, iss_errors = load_issues()
    issues = list(issues) + rel_errors + study_errors + rev_errors + iss_errors

    for (pid, version), rec in sorted(protocols.items()):
        issues.extend(validate_protocol(rec, pid, version))
    for (rid, version), rec in sorted(releases.items()):
        issues.extend(validate_release(rec, rid, version))
    issues.extend(_check_release_dois(releases))
    for (sid, version), rec in sorted(studies.items()):
        issues.extend(validate_study(rec, sid, version))
    for rid, rec in sorted(reviews.items()):
        issues.extend(validate_review(rec, rid))
    for iid, rec in sorted(issue_recs.items()):
        issues.extend(validate_issue(rec, iid))

    for (sid, version), rec in sorted(studies.items()):
        if not isinstance(rec, dict):
            continue
        key = f"studies/{sid}/{version}"
        proto = rec.get("protocol")
        if isinstance(proto, dict):
            pkey = (proto.get("ref"), proto.get("version"))
            protocol_rec = protocols.get(pkey)
            if protocol_rec is None:
                _err(issues, key, f"protocol {pkey[0]!r} version {pkey[1]!r} does not "
                                  f"exist under research/protocols/")
            elif isinstance(protocol_rec, dict):
                check_study_against_protocol(rec, key, protocol_rec, issues)

    obs_records, obs_errors = ol.load_all()
    issues.extend(obs_errors)

    for (rid, version), rec in sorted(releases.items()):
        if not isinstance(rec, dict):
            continue
        key = f"releases/{rid}/{version}"
        proto = rec.get("protocol")
        protocol_rec = None
        if isinstance(proto, dict):
            pkey = (proto.get("ref"), proto.get("version"))
            protocol_rec = protocols.get(pkey)
            if protocol_rec is None:
                _err(issues, key, f"protocol {pkey[0]!r} version {pkey[1]!r} does not "
                                  f"exist under research/protocols/")
        if isinstance(protocol_rec, dict):
            check_release_against_protocol(rec, key, protocol_rec, issues)

        _check_evidence_join(rec, rid, version, obs_records, issues)
        _check_study_join(rec, rid, version, studies, issues)
        _check_endpoint_refs(rec, rid, version, studies, issues)

        # What this version was published to answer. Typed, because a version
        # may address an aggregated issue or a single review, and the two are
        # different objects with different provenance.
        for i, ref in enumerate(rec.get("release", {}).get("addresses") or []):
            w = f"{key}.release.addresses[{i}]"
            if not isinstance(ref, dict):
                _err(issues, w, "must be a mapping {kind, ref}")
                continue
            kind, target = ref.get("kind"), ref.get("ref")
            if kind == "issue" and target not in issue_recs:
                _err(issues, w, f"issue {target!r} does not exist in research/issues/")
            elif kind == "review" and target not in reviews:
                _err(issues, w, f"review {target!r} does not exist in research/reviews/")
            elif kind not in ("issue", "review"):
                _err(issues, w, f"kind is {kind!r}; a release addresses an issue or a review")

    # The other half of the edge: an observation naming a release.
    for study_key, rec in sorted(obs_records.items()):
        if not isinstance(rec, dict):
            continue
        release = (rec.get("study") or {}).get("release")
        if not isinstance(release, dict):
            continue
        pair = (release.get("ref"), release.get("version"))
        if pair not in releases:
            _err(issues, f"observations/{study_key}", f"study.release names "
                 f"{pair[0]!r} version {pair[1]!r}, which does not exist under "
                 f"research/releases/")
            continue
        _check_analysis_refs(rec, study_key, releases[pair], issues)
        _check_release_cites_observations(rec, study_key, releases[pair],
                                          pair[0], pair[1], issues)

    for rid, rec in sorted(reviews.items()):
        if isinstance(rec, dict):
            _check_review_target(rec, rid, protocols, releases, reviews, issue_recs,
                                 obs_records, issues, f"reviews/{rid}",
                                 (rec.get("review") or {}).get("target"))
            for ref in (rec.get("review") or {}).get("issues") or []:
                if ref not in issue_recs:
                    _err(issues, f"reviews/{rid}", f"names issue {ref!r}, which does not "
                                                   f"exist in research/issues/")
            dup = ((rec.get("review") or {}).get("assessment") or {}).get("duplicate_of")
            if dup and dup not in reviews:
                _err(issues, f"reviews/{rid}", f"assessment.duplicate_of names review "
                                               f"{dup!r}, which does not exist")

    for iid, rec in sorted(issue_recs.items()):
        if not isinstance(rec, dict):
            continue
        block = rec.get("issue") or {}
        _check_review_target(rec, iid, protocols, releases, reviews, issue_recs,
                             obs_records, issues, f"issues/{iid}", block.get("target"))
        # Every review an issue names must exist, and the aggregation edge must
        # agree from both ends where both ends wrote it: a review claiming an
        # issue that does not list it is the half-written edge again.
        for field in ("raised_by", "supporting", "disputing", "response"):
            for ref in block.get(field) or []:
                if isinstance(ref, str) and ref not in reviews:
                    _err(issues, f"issues/{iid}", f"{field} names {ref!r}, which is not a "
                                                  f"review in research/reviews/")
        named_here = {r for f in ("raised_by", "supporting", "disputing", "response")
                      for r in (block.get(f) or []) if isinstance(r, str)}
        for rid, rrec in reviews.items():
            if iid in (((rrec or {}).get("review") or {}).get("issues") or []):
                if rid not in named_here:
                    _err(issues, f"issues/{iid}", f"review {rid!r} names this issue but the "
                                                  f"issue does not name it back in "
                                                  f"raised_by/supporting/disputing/response")
        # A resolution that points at a release version must point at one that
        # exists — otherwise "fixed in 1.1.0" is a claim nobody can follow.
        res = block.get("resolution") or {}
        rref = res.get("resulting_release")
        if isinstance(rref, dict):
            pair = (rref.get("ref"), rref.get("version"))
            if pair not in releases:
                _err(issues, f"issues/{iid}.resolution", f"resulting_release {pair[0]!r} "
                     f"version {pair[1]!r} does not exist")
    return issues


def _check_endpoint_refs(rel, rid, version, studies, issues):
    """An `endpoint_ref` must name an endpoint the plan actually declares.

    Unresolvable is the failure this catches: an analysis claiming to report a
    planned endpoint that the plan does not contain reads, from the release, as
    a prespecified result."""
    st = rel.get("study")
    if not isinstance(st, dict):
        return
    target = studies.get((st.get("ref"), st.get("version")))
    if not isinstance(target, dict):
        return                      # _check_study_join already reported it
    names = {e.get("name") for e in (target.get("endpoints") or [])
             if isinstance(e, dict)}
    key = f"releases/{rid}/{version}"
    for i, a in enumerate(rel.get("analyses") or []):
        if not isinstance(a, dict):
            continue
        for ref in a.get("endpoint_refs") or []:
            if ref not in names:
                _err(issues, f"{key}.analyses[{i}]",
                     f"endpoint_refs names {ref!r}, which is no endpoint in the plan "
                     f"this release reports ({st.get('ref')} {st.get('version')})")


def _check_study_join(rel, rid, version, studies, issues):
    """A release naming a plan must name one that exists and came FIRST.

    The ordering check is the one with teeth. A plan published after the report
    it plans is the exact artifact prespecification exists to make impossible,
    and nothing about the file itself reveals it — only its date does."""
    st = rel.get("study")
    if not isinstance(st, dict):
        return
    key = f"releases/{rid}/{version}"
    pair = (st.get("ref"), st.get("version"))
    target = studies.get(pair)
    if target is None:
        _err(issues, key, f"study.ref {pair[0]!r} version {pair[1]!r} does not exist "
                          f"under research/studies/")
        return
    plan_at = (target.get("study") or {}).get("effective_from") \
        if isinstance(target, dict) else None
    rep_at = (rel.get("release") or {}).get("released_at")
    if isinstance(plan_at, (str, date)) and isinstance(rep_at, (str, date)) \
            and str(plan_at) > str(rep_at):
        _err(issues, key, f"the plan it names takes effect {plan_at}, after this "
                          f"release's {rep_at}. A plan written after its own findings "
                          f"plans nothing")


def _check_evidence_join(rel, rid, version, obs_records, issues):
    """A release's evidence ref resolves, AND the record names the release back.

    Both directions, because a half-written edge is the worst of the three
    states: it reads as a working link from whichever side you happen to
    arrive on, and only a reader who checks the other side ever finds out."""
    key = f"releases/{rid}/{version}"
    for i, e in enumerate(rel.get("evidence") or []):
        if not isinstance(e, dict):
            continue
        ref = str(e.get("ref") or "")
        m = EVIDENCE_REF_RE.match(ref)
        if not m:
            continue
        study_key, obs_id = m.group(1), m.group(2)
        rec = obs_records.get(study_key)
        if not isinstance(rec, dict):
            _err(issues, f"{key}.evidence[{i}]",
                 f"observations/{study_key}.yaml does not exist")
            continue
        ids = {o.get("id") for o in (rec.get("observations") or []) if isinstance(o, dict)}
        if obs_id not in ids:
            _err(issues, f"{key}.evidence[{i}]",
                 f"observations/{study_key}.yaml has no observation {obs_id!r} "
                 f"(it has: {', '.join(sorted(str(i) for i in ids)) or 'none'})")
            continue
        named = (rec.get("study") or {}).get("release") or {}
        if named.get("ref") != rid:
            _err(issues, f"{key}.evidence[{i}]",
                 f"observations/{study_key}.yaml does not name this release back "
                 f"(study.release.ref is {named.get('ref')!r}, expected {rid!r}) — "
                 f"an edge written from one side only reads as working from that side")


def _check_release_cites_observations(rec, study_key, release, rid, version, issues):
    """The mirror of _check_evidence_join, walked from the observation side.

    _check_evidence_join catches a release that cites an observation nobody
    wrote. This catches the opposite and more common failure: an observation
    record that names a release which never names it back. That edge reads as
    working from the observation, and from the release the finding simply is
    not there — a release whose `evidence:` is short, or missing entirely,
    looks complete, because absence has no anchor to be absent from.

    Every observation, not just the record: a release citing one finding out of
    five leaves four that no reader arriving from the release can reach, and
    the release is the front door."""
    key = f"releases/{rid}/{version}"
    cited = {str(e.get("ref")) for e in (release or {}).get("evidence") or []
             if isinstance(e, dict)}
    for o in rec.get("observations") or []:
        if not isinstance(o, dict) or not o.get("id"):
            continue
        ref = f"{study_key}/{o['id']}"
        if ref not in cited:
            _err(issues, key,
                 f"observations/{study_key}.yaml names this release but the release "
                 f"does not cite {ref!r} in `evidence:` — the finding is unreachable "
                 f"from the release that published it")


def _check_analysis_refs(rec, study_key, release, issues):
    """An observation's `analysis_ref` names an analysis the release declares.

    This is the link that makes "why does the wiki believe this" reach the
    code rather than stopping at a citation."""
    declared = {a.get("id") for a in (release or {}).get("analyses") or []
                if isinstance(a, dict)}
    for o in rec.get("observations") or []:
        if not isinstance(o, dict):
            continue
        ref = o.get("analysis_ref")
        if ref and ref not in declared:
            _err(issues, f"observations/{study_key}/{o.get('id')}",
                 f"analysis_ref {ref!r} names no analysis in the release it cites "
                 f"({', '.join(sorted(str(d) for d in declared)) or 'none declared'})")


def _check_review_target(rec, rid, protocols, releases, reviews, issue_recs,
                        obs_records, issues, key, target):
    """A review or issue must point at something that exists, at the version it
    read. Shared by both, because "the thing you are talking about" is the same
    question whichever object is asking it."""
    if not isinstance(target, dict):
        return
    kind, ref, version = target.get("kind"), target.get("ref"), target.get("version")
    if kind == "protocol" and (ref, version) not in protocols:
        _err(issues, key, f"target protocol {ref!r} version {version!r} does not exist")
    elif kind == "release" and (ref, version) not in releases:
        _err(issues, key, f"target release {ref!r} version {version!r} does not exist")
    elif kind == "review" and ref not in reviews:
        _err(issues, key, f"target review {ref!r} does not exist")
    elif kind == "issue" and ref not in issue_recs:
        _err(issues, key, f"target issue {ref!r} does not exist")
    elif kind == "claim" and not (WIKI_ROOT / "claims" / f"{ref}.md").is_file():
        _err(issues, key, f"target claim claims/{ref}.md does not exist")
    elif kind in RELEASE_LOCAL_KINDS:
        # <release-id>/<version>/<local-id>, resolved inside the release that
        # declares it. Neither analyses nor datasets are files of their own yet.
        parts = str(ref or "").split("/")
        if len(parts) != 3:
            _err(issues, key, f"target {kind} ref {ref!r} must be "
                              f"'<release-id>/<version>/<{kind}-id>'")
            return
        rel = releases.get((parts[0], parts[1]))
        if not isinstance(rel, dict):
            _err(issues, key, f"target {kind} names release {parts[0]!r} version "
                              f"{parts[1]!r}, which does not exist")
            return
        declared = {d.get("id") for d in rel.get(RELEASE_LOCAL_KINDS[kind]) or []
                    if isinstance(d, dict)}
        if parts[2] not in declared:
            _err(issues, key, f"release {parts[0]}/{parts[1]} declares no {kind} "
                              f"{parts[2]!r} (it has: "
                              f"{', '.join(sorted(str(d) for d in declared)) or 'none'})")
    elif kind == "evidence":
        m = EVIDENCE_REF_RE.match(str(ref or ""))
        if not m:
            _err(issues, key, f"target evidence ref {ref!r} must be "
                              f"'<study-key>/<observation-id>'")
            return
        study_key, obs_id = m.group(1), m.group(2)
        obs = obs_records.get(study_key)
        ids = {o.get("id") for o in (obs or {}).get("observations") or []
               if isinstance(o, dict)} if isinstance(obs, dict) else set()
        if obs_id not in ids:
            _err(issues, key, f"target evidence {ref!r} does not resolve in observations/")
