# The research layer — schema (version 1)

The rest of this wiki records **what we currently believe**. This folder records
**where that came from and how it can be interrogated**.

```
RESEARCH LAYER                     KNOWLEDGE LAYER

What happened?                     What do we currently believe?
How was it investigated?           What propositions are supported?
Under what conditions?             What theories/patterns follow?
What evidence resulted?
Who challenged or reproduced it?
```

```
Protocol ──> Study ──> Research Release ──> Evidence ──> Claim
                                               ^
                                      Review ──┴── Issue
```

> Field reference below. The rationale, and the reading of the existing code
> that produced it, is in `scripts/research_lib.py`.

---

## There is no `evidence/` folder, and that is the main decision here

`observations/` **already is** the evidence layer. Its `study:` block is *"the
SOURCE — what the report is, and by what method it produced results"*, and its
observations are the individual results, each with its own arms, comparison,
analysed sample, timepoint, uncertainty and `observability`. A second object
called Evidence would hold the same fields about the same results, and two
records of one finding is the exact drift shape this repo has lost weeks to on
DOIs.

So a release does not restate its findings. It **names** them, and they name it
back:

```yaml
# research/releases/<id>/<version>.yaml
evidence:
  - ref: example-spaced-review-2026/retention-four-week

# observations/example-spaced-review-2026.yaml
study:
  release: {ref: example-spaced-review-scheduling, version: 1.0.0}
```

Both halves are required to agree, because a half-written edge is worse than no
edge: it reads as a working link from whichever side you arrive on, and only a
reader who checks the other side ever finds out.

**Enforced in both directions, which it was not at first.** The original check
walked release → observation only, so a dangling `ref` failed but a *missing*
one passed — and missing is the direction that actually happens. A release whose
`evidence:` is short, or absent entirely, looks complete from the release,
because absence has no anchor to be absent from. The mirror check walks the
other way: every observation in a record that names a release must be cited back
by that release. Every observation, not the record — a release citing one
finding out of five leaves four that no reader arriving from the front door can
reach. The gap was found by a release with eight findings and no `evidence:`
key at all, which both checkers called clean.

Tested the same way as the protocol checks below — by mutation against the
fixture: drop one `evidence` ref, drop the block entirely, give an analysis a
file path for `outputs`, give it an id no dataset declares. Each produces
exactly the errors it should, and a correct `outputs` naming a declared dataset
produces none.

**What changed in `observations/` to make this work** — three fields, and no new
object:

| field | why |
|---|---|
| `study.release: {ref, version}` | The source is a release of ours rather than a paper we read. It **replaces** `citation`: a release already carries title, authors, version and date, and writing them again here would be a second copy. Exactly one of the two is required. |
| `appears_in[].bearing` | **Required.** `supports` / `contradicts` / `qualifies`. The direction is a property of the *edge*, not of either end — one result supports one claim and qualifies another. |
| `appears_in[].anchor` | Now **optional**. See below. |
| `observations[].analysis_ref` | Which declared analysis produced this result, closing the chain to the code and the data. |

**`anchor` became optional, and that is the separation between the two layers
rather than a relaxation.** A record may name the proposition it bears on before
anybody has written it into that claim's argument — which is the normal state
for new evidence, and the state this repo wants, because promoting evidence into
a claim's `## Evidence` section is an editorial act and must stay one. When an
anchor *is* given it is still ratcheted: a rename fails lint instead of silently
orphaning the record.

---

## Where the records live

```
research/
  SCHEMA.md
  protocols/<id>/<version>.yaml     versioned, immutable
  studies/<id>/<version>.yaml       versioned, immutable — the PLAN
  releases/<id>/<version>.yaml      versioned, immutable
  reviews/<review-id>.yaml          not versioned; a changed mind is a new review
  issues/<issue-id>.yaml            one problem, however many people found it
```

**Immutability is structural, not a promise.** A version is a *file*: publishing
1.1.0 writes a new file and never touches 1.0.0. "Never silently rewrite what an
earlier release claimed" is then a property of the layout rather than a rule
somebody has to remember.

**Which version is current is derived — the highest semver present — and never
stated.** Stating it would require editing an older file to say it is no longer
current, reintroducing exactly the edit the layout exists to prevent.

**The cost is real and visible in the fixture:** 1.1.0 repeats almost everything
from 1.0.0, because a version has to stand alone to be citable on its own. That
is the trade, and it is the right way round — storage is cheap and a rewritten
record is unrecoverable.

**These are not wiki pages.** They carry no `type:` frontmatter, no page-type
banner, no `id:` in the design-spec sense, and they are absent from
`wiki-index.json`, the mkdocs nav and `okf_lib.CONTENT_FOLDERS` — the same
arrangement `observations/` has, for the same reason. Unattended batch tools
(`sync_evidence_codes`, `add_type_banner`, `build_indexes`, the enrichment
chain) iterate the content folders and rewrite what they find. An immutable
versioned object must not live where a batch job rewrites things. How a release
is *rendered* for a reader is deliberately a separate problem: see "Presentation"
below.

---

## Protocol

A configuration file, not a checkbox. `IRB approved: yes` records that somebody
decided and nothing about *what* was decided; written as configuration, the
rules can be **checked** (see "The two enforcement checks" below).

**This layer records governance. It does not constitute it.** A protocol object
is not an IRB, an ethics committee, a DPIA or a legal basis. `external_review`
exists so a release can never imply an approval it does not have.

```yaml
schema_version: 1

protocol:
  id:                    # == the directory name
  version:               # == the filename stem, semver
  title:                 # required
  effective_from:        # required
  supersedes:            # an earlier version in this directory
  change_note:           # REQUIRED when supersedes is present

participants:
  population:            # required
  recruitment:           # required
  inclusion: [...]       # required
  exclusion: [...]       # required
  vulnerable_populations:          # required; [] is a CLAIM, absence is not
    - {group, safeguards: [...]}
  age_assurance:                   # required — HOW age was established, not what the
    method:                        # criterion says. verified-document | verified-third-party
                                   # | self-attested | inferred | not-established
    jurisdiction:                  # REQUIRED with it: the operative consent age is set per
                                   # member state, so a band without one decides nothing.
                                   # Reasoning adopted from the pipeline's row-level gate.
  compensation: {kind, detail}     # required; `{kind: none}` is an answer

consent:
  required:                        # required, boolean
  mechanism:                       # explicit | broad | opt-out | waived
                                   # | not-applicable | unspecified
  basis:                           # optional — participant-consent | terms-of-service
                                   # | licence | terms-of-use | not-established.
                                   # ON WHAT BASIS *WE* MAY PROCESS. See "Secondary
                                   # data" below; `licence` and `terms-of-use` are
                                   # the two that relax a check, and
                                   # is narrowly guarded.
  licence:                         # required when basis is `licence`, refused otherwise
    {id, ref, holder}              # the instrument, where to read it, and WHO GRANTED
                                   # it — never the participant
  secondary_use_caveats: [...]     # required and NON-EMPTY when basis is `licence`
                                   # — what the licence does NOT settle
  sources_uniformly_governed:      # REQUIRED with `basis` — boolean. Does that one
                                   # value cover every source the protocol governs?
  additional_bases: [...]          # required and non-empty when the above is false
    - {source, basis, note}        # what else governs, and prose because the enum is
                                   # exactly what could not express it
  information_provided: [...]      # required when consent is required — WHAT THE
                                   # PARTICIPANT WAS SHOWN. Consent is only
                                   # meaningful for what was disclosed.
  withdrawal:                      # required when consent is required
    allowed:
    mechanism:
    effect_on_collected_data:      # required — "you may withdraw" and "what
                                   # happens to what you already gave us" are
                                   # two promises; only the second is operational
  permitted_uses:                  # required — a MAPPING, not a list. See below.
    internal-pipeline-validation:  # permitted | prohibited | unspecified
    product-improvement:
    research-analysis:
    research-publication:
    secondary-research-by-others:
    model-training:
  permitted_uses_note:             # prose beside the classes, never instead of them
  ai_processing_disclosed:         # required — true | false | unspecified
                                   # | not-applicable (and `not-applicable` is
                                   # REQUIRED when basis is `licence`)
  ai_processing_detail:            # required when disclosed is true

data:
  collected:                       # required, non-empty
    - {item, purpose, identifiability}      # purpose required per item
  prohibited: [...]                # required — what must NEVER be collected, so a
                                   # later batch can be refused on this line
  identifiability: {collected, published}   # required, both
  deidentification:                # required when collected is identified/pseudonymised
    {method, applied_at, reversible, key_holder}
  retention: {raw, derived, basis} # raw and derived required
  storage:                         # the three controls are TRI-STATE: true | false |
    location:                      # unspecified. The first real protocol forced that — a
    encryption_at_rest:            # bare boolean gave an author who had not checked the
    encryption_in_transit:         # hosting config only "claim true" or "claim false", and
    access_logging:                # both assert something about an unexamined system.
  access:                          # required, keyed by access class
    raw: [...]
    derived: [...]
    published: [...]

risks:
  classification:                  # minimal | more-than-minimal | not-determined
  identified: [{risk, mitigation}] # mitigation required per risk

external_review:
  status:            # approved | exempt | not-required | not-determined | pending
  authority:         # required for approved / exempt / pending
  approval_id:       # required for approved
  determination:     # required for exempt / not-required

deviations: [...]    # {at, description, reported_to, resolution} — append-only

provenance: {source_type, created_at, authored_by, verification, verified_by}
```

**`status` is a five-value vocabulary, not a boolean**, because the two
questions a boolean collapses are both load-bearing: `exempt` means an authority
determined so and can be named, `not-required` means *we* reasoned that no
external review applies — a claim by us, recorded as one — and `not-determined`
says nobody has established either. It is also deliberately not spelled
`yes`/`no`: YAML 1.1 reads a bare `yes` as the boolean `True`, so `required: yes`
arrives as `True` and fails a string check for reasons no author can see. That
happened while writing this fixture.

**`permitted_uses` is a mapping of closed classes, not a list of sentences, and
the first real protocol is what forced that.** Platform telemetry collected under
terms of service, with no research consent step, may legitimately be used to
check that a pipeline works and may **not** be published as research. Written as
free text that distinction is a sentence nobody reads; written as classes it is a
release being refused. An **absent** class means `unspecified` — nobody
established anything — so absence is safe by construction, and adding a class to
the vocabulary later cannot invalidate an already-frozen protocol file.

`consent.secondary_research_use` was a separate tri-state flag in the first
draft. It is exactly `permitted_uses: {secondary-research-by-others: ...}` said a
second way, so it is now **refused by name** — two places to state one fact is the
drift shape this repo has lost weeks to.

**`deviations:` is appended to a frozen file, which is the one place that is
allowed.** A deviation is a fact about the version that was in force when it
happened; recording it as a new version would assert that the rules changed,
which is a different and false statement. Whether it should instead be an
append-only NDJSON log beside the object — the shape `manifest.ndjson` and
`authorities.ndjson` already use here — is **open**, and left open until a real
deviation exists.

---

## Study — the plan, which is what a reviewer actually reads

A protocol governs a *family* of investigations. A release reports one that has
finished. Between them sits the thing an IRB is actually handed: a plan for one
study, written before it runs.

**Why this is not a release, which is the decision the rest of the object
follows from.** A release IS a publication — the layer already refuses one whose
protocol does not carry `permitted_uses['research-publication'] == permitted`.
A plan is not a publication. Folding the two together forces one of two bad
outcomes:

- planning becomes impossible wherever publication is prohibited, which is
  exactly the internal pipeline-validation case `lazuli-platform-telemetry`
  describes; or
- the publication gate is weakened to let plans through, which is the check the
  layer exists to enforce.

Neither is acceptable, so the plan is its own object. It is also the object a
reviewer reviews: BRANY's SBER template asks for a study plan, not a paper.

**What lives here rather than on the protocol, and why.** The governing rule is
the one `observations/` already established: *put information at the lowest
level at which it actually varies.* A protocol has no single question, no
enrolment target and no endpoint, because it governs many studies. So
`question`, `background`, `design`, `setting`, `resources`, `enrolment`,
`timelines`, `procedures`, `endpoints`, `analysis_plan`, `benefits`,
`participant_burden`, `results_sharing` and `community_involvement` are all
properties of the study.

**Counts carry their unit.** `enrolment.planned: {value: 480, unit: students}`,
because in a cluster design the number randomised and the number analysed are
different numbers of different things, and a bare integer reports them
interchangeably.

**A declared endpoint is not a measured one, and the schema keeps them apart.**
`endpoints[]` here says what the study set out to test; `observations/` records
what was measured. The difference between the two lists is precisely what
preregistration exists to police, and it is only visible because they are
separate records. At least one endpoint must carry `role: primary` — a plan with
only secondary endpoints has not said what it is testing.

**`status` changes over time and the file is immutable, so a transition is a
version bump.** That is the point rather than a cost: a material change writes a
new version, which invalidates the conformance result computed against the old
one, which is the escalation mechanism.

### `conformance` is machine-authored; `determination` is not

These are two blocks, deliberately, and the separation is the same discipline
`sources/authorities.ndjson` enforces when `append_authority()` refuses any
verifier that is not `human:<id>`.

- **`conformance`** records what a MACHINE computed: which ruleset, at which
  version, on what date, with which checks passing or failing. A result that
  does not name the ruleset it was computed against cannot be re-checked or
  superseded, so `ruleset: {ref, version}` is required.
- **`determination`** records what a PERSON or a BODY decided. Anything beyond
  `not-sought` / `pending` requires an `authority` and a `determined_by`, and
  `determined_by` must be `human:<id>` or `org:<id>`. **A machine may compute
  conformance and may never record a determination.** A machine-written
  determination is an unverified assertion wearing a badge that says otherwise.

`conformance.result` must also agree with the checks it claims to summarise: a
`conforming` stamped over a failing check fails validation, because that summary
is precisely the claim a reviewer would be relying on.

### A declared endpoint is not a prespecified hypothesis

`measure` says what will be measured and `analysis_plan.tests` says how it will
be analysed. Neither says **what result would count against the thing being
tested**, and without that every outcome can be narrated afterwards as a success
and the plan is a timestamp on a wish.

```yaml
endpoints:
  - name: Four-week retention
    role: primary
    measure: Proportion correct on the four-week retention check
    timepoint: Four weeks after the final unit
    prespecified_prediction:
      prediction: The spaced arm scores higher, by at least 3 percentage points.
      disconfirming_result: >-
        A difference smaller than 3 points, or favouring the massed arm. A
        confidence interval containing zero disconfirms it regardless of the
        point estimate.
```

**Required on a `primary` endpoint**, because a plan's primary endpoint IS its
hypothesis. Optional on `secondary` and `safety`. **Refused on `exploratory`** —
an endpoint with a prediction is not exploratory, and carrying both is precisely
how an exploratory result is reported later as though it had been predicted.

**There is deliberately no `mode: confirmatory | exploratory` field.** `role`
already draws that distinction, and a second field saying the same thing is the
drift shape this repo has lost weeks to. Declaring an endpoint exploratory *in
advance* is the half people forget and the half that protects the work.

### Enforcement: protocol as ceiling, study as actual

Three checks are implemented, narrowly, the same way the release checks were —
and each was verified by mutating the fixture until it fired:

1. **A study may not enrol a special population its protocol does not permit.**
   `not-addressed` on the protocol is not permission; it means nobody stated a
   position, which is the state that needs fixing.
2. **Consent required by the protocol cannot be documented as `none`** unless a
   waiver is recorded. A waiver of documentation is a determination, not a
   default.
3. **A study enrolling minors requires the protocol's `consent.minors` block** —
   age of majority and its jurisdiction, whose permission, whose assent, how it
   is documented, and what happens when a subject attains majority mid-study.

---

## What the protocol gained, and why every addition is optional

A protocol version is an immutable file. A newly *required* field would
retroactively invalidate every protocol already frozen — so each of these is
validated only if present:

| field | the question it answers |
|---|---|
| `participants.special_populations` | an explicit position on each of the four classes a reviewer requires one for |
| `consent.process` | where and when consent is obtained, by whom, after what waiting period, in which languages, documented how |
| `consent.waiver` | which waiver applies, justified against each of the five regulatory criteria as separate checkable fields |
| `consent.minors` | everything that becomes necessary once a subject is a child |
| `consent.withdrawal.investigator_initiated` | withdrawal *without* the subject's consent, which is a different promise from withdrawal by them |
| `data.subject_privacy` | intrusiveness — **not** data confidentiality |
| `risks.identified[].{probability,magnitude,duration,reversibility}` | the dimensions of a risk, rather than only its name and mitigation |
| `sites` | multi-site conduct and per-site approvals |

**What optionality buys is expressibility, not enforcement**, and that is worth
saying plainly. Before these fields, "nobody established this" could not be
*said* — the question had no home. After them, an absent field reads as
unestablished rather than as a question the schema cannot pose. Rendering the
three pre-existing protocols against a reviewer's template shows it directly:
they went from 13–14 sections the schema could not answer at all to 0–1, without
a single frozen file being touched.

**`data.subject_privacy` is the one most easily got wrong.** A reviewer's
template is explicit that it is not about storage: it covers how subjects are
approached, how they are put at ease, and how the team is entitled to reach any
source of information about them. Answering it from the storage and access
fields would answer a different question convincingly, which is worse than not
answering it.

---

## The plan-to-report edge, and the diff across it

**A release names the study it reports.** The module docstring said so from the
start and nothing implemented it, so a plan and the report of it were two
unconnected files and no reader arriving at either could reach the other.

```yaml
study: {ref: <study-id>, version: <semver>}   # or:
no_study_reason:                              # ...why there was no plan
```

Same shape as `protocol:`, and the same reason for the escape hatch: a secondary
analysis of somebody else's published data genuinely has no plan of ours, and
"nobody wrote one" is a different answer that has to stay sayable. The plan's
`effective_from` is checked against the release's `released_at` — a plan written
after its own findings plans nothing, and only the dates reveal it.

**Every analysis in a release says whether it was prespecified.**
`analyses[].prespecified` is required and never defaulted: an absent value would
make "nobody said" indistinguishable from "this was planned". `false` is an
ordinary, honest value — a reviewer's question answered after the fact is good
practice. What would not be is that analysis appearing with nothing to say it
arrived late.

**`analyses[].endpoint_refs` is a list, and the first draft of `--deviations` is
why it exists at all.** That version inferred the endpoint-to-analysis link from
word overlap between endpoint names and analysis titles, and immediately
reported a `Course completion` endpoint as unreported on a release that reports
it. A fuzzy join that is wrong is worse than no join, because the output looks
like a finding. It is declared, resolved against the plan, or absent — and where
no analysis declares one, `--deviations` says endpoint coverage is *not
checkable* rather than guessing. A **list** because one analysis routinely
answers several endpoints: `retention-model` produces both the retention
estimate and the completion null.

```
$ python3 scripts/check_research.py --deviations example-spaced-review-scheduling
study example-spaced-review-scheduling 1.0.0 (effective 2026-09-04)
  endpoint [primary] Four-week retention  (predicted)
  endpoint [secondary] Course completion  (predicted)
  endpoint [exploratory] Reflection code frequency  (no prediction)
  release example-spaced-review-scheduling 1.0.0 (2026-09-11):
    no deviation from the plan
  release example-spaced-review-scheduling 1.1.0 (2026-09-18):
    + time-on-task-model  run but not in the plan
```

**It reports rather than judges.** That added analysis answers an issue a
reviewer raised against 1.0.0, which is exactly what should happen.

---

## Research Release

The principal aggregate: one versioned, citable investigation.

```yaml
schema_version: 1

release:
  id:                  # == the directory name
  version:             # == the filename stem, semver
  title:               # required
  question:            # required — the QUESTION, not the finding
  released_at:         # required
  doi:                 # OPTIONAL — reserved BEFORE the file is frozen, then published
                       # (scripts/mint_release_doi.py; research/PUBLISHING.md). Bare
                       # 10.x/y form. Only on a source_type: research release; one per
                       # version, never shared.
  doi_registrar:       # required with doi — zenodo | datacite | crossref
  supersedes:          # an earlier version
  change_note:         # REQUIRED when supersedes is present
  addresses:           # [{kind: issue|review, ref}] — what this version answers

protocol: {ref, version}     # required, OR:
no_protocol_reason:          # ...why this investigation has no protocol of ours

research_design:
  family:              # required — the SAME closed vocabulary observations use
  detail:
  preregistration: {registered, ref, note}

datasets:
  - id: title: grain:          # grain required — the unit of a row
    format:                    # parquet | csv | ndjson | ...
    location: {kind, ref}      # url | doi | s3 | gcs | git | internal
                               # | physical | not-yet-deposited
    sha256:                    # REQUIRED once deposited
    rows: size_bytes:
    identifiability:           # required
    access:                    # required — raw | derived | published
    derived_from: [dataset ids]
    published_group_results:   # only for figures read out of published articles
      individual_records: false
      article_column:          # the column naming each row's article
      place_column:            # the column naming its page, table or figure
      ai_reading:              # that a model read the articles, and how it was checked

analyses:
  - id: title:
    code: {repo, commit, path}     # a COMMIT, never a branch or tag
    environment: {kind, detail, lockfile}
    inputs: [dataset ids]          # required, non-empty, must resolve
    outputs: [dataset ids]         # optional; must resolve if given.
                                   # a result FILE belongs in artifacts:
    ai_processing:                 # required — true | false | unspecified

evidence:
  - {ref: "<study-key>/<observation-id>", note}

artifacts:
  - {id, kind, title, location}    # renderings: brief, notebook, PDF, dashboard

interpretation:        # required — what the authors think it means
limitations: [...]     # required, non-empty
funding:               # required
conflicts:             # required
provenance: {authors: [{id, role}], source_type, created_at,
             software_versions, verification, verified_by}
```

**There is no `claims:` block, on purpose.** The claim edge is per-*evidence* and
carries a direction, and it already lives on the observation's `appears_in`. A
release-level list would be a second place for the same edge to be stated, with
no way to tell which was right when they disagreed.

**Large research artifacts stay outside the wiki.** What is held here is what is
needed to *find* the data and to prove that what was found is what was analysed:
a location, a hash, a grain, and the access class it falls under. A Parquet table
of attempt events does not belong in a git repository of markdown, and a summary
of it here would be a second version of the numbers.

### The two enforcement checks

The arrow the protocol object exists for — *machine-readable protocol →
automated checking*. Both are narrow on purpose: this is a demonstration, not a
policy engine, and a rule that fires on a case nobody has met is a rule nobody
trusts.

1. **A dataset may not be more identifiable than its protocol permits at its
   access class.** `identified > pseudonymised > deidentified > aggregate`;
   `published` is bounded by `data.identifiability.published` (the promise made
   to the participant), `raw` and `derived` by `.collected`.
2. **An analysis declaring `ai_processing: true` requires a basis** — either
   `consent.ai_processing_disclosed: true`, or a complete licence basis (see
   "Secondary data" below). `unspecified` fails as well as `false` — silence is
   not permission.
3. **A release requires `permitted_uses['research-publication'] == permitted` on
   its protocol.** A release *is* a publication, so naming a protocol that does
   not permit publication is the release saying it may not exist. `prohibited`
   and absent both fail and are reported differently, because "we decided not
   to" and "nobody has decided" are different states, and only the second is
   fixed by asking somebody.

All three were tested against the fixture by mutation — publishing a pseudonymised
dataset, running an AI analysis under a protocol that did not disclose it, and
publishing from data whose protocol does not permit publication — each producing
exactly one error naming the field that governs it. The licence basis added to
check 2 was tested the same way: six mutations, each breaking one of its
conditions, each producing an error naming that condition.

---

## Secondary data, and why check 2 needed a second path

**Check 2 was written for first-party collection and fired on the common case.**
It assumes a consent step exists and that somebody can be asked what it said.
That holds for a platform's own telemetry. It does not hold for most of what a
knowledge base reasons over: published papers, open corpora, data another team
collected under terms nobody here has read. Secondary use is the **default**
here, and first-party collection is the exception.

The first real release to hit this was a benchmark scoring an automated grader
against two CC-BY-4.0 corpora of student work. Every analysis processed that
text with a model, so every analysis declared `ai_processing: true` — and the
honest value of `ai_processing_disclosed` was `unspecified`, because the
participants are unreachable and what they were told was told to somebody else
years earlier. The release could not validate, and nothing about it was wrong.

**The failure mode that matters is not the red check.** It is that a rule which
mostly fires on valid work gets routed around, and the way people route around
this one is by typing `true`. That asserts something about participants nobody
established, permanently, in a file that reads as verified — the exact failure
the tri-state exists to prevent.

So `consent.basis` names what **we** process on, and one of its values opens a
second path:

```yaml
consent:
  basis: licence
  licence:
    id: CC-BY-4.0
    ref: "https://creativecommons.org/licenses/by/4.0/"
    holder: the depositing research group, who collected and released the corpus
  required: false
  ai_processing_disclosed: not-applicable
  secondary_use_caveats:
    - NOT ESTABLISHED whether participants were told a model might process this
```

**`holder` is required because it is never the participant.** A depositor can
grant *us* reuse rights over what they collected. They cannot retroactively tell
*their* participants what a later team would do. Naming the grantor keeps those
two apart on the page.

**`secondary_use_caveats` is the only non-empty-required list in this schema.**
Elsewhere an empty list is a legal value meaning "somebody considered this and
ruled nothing out". Here there is always something unknown, so an empty list
would be a false statement rather than a modest one. The licence answers what we
may do; it does not answer what the people in the data agreed to, and the record
has to keep those apart rather than let the first stand in for the second.

**`ai_processing_disclosed: not-applicable`, not `unspecified`.** `unspecified`
means nobody looked, which is a different state and one somebody can still fix by
asking. Under a licence basis nobody can ask, and the author has to say which of
the two this is.

### Two instruments, one set of guards

`licence` came first and its guards read as though they were about licensing.
Re-read, **not one of them is.** They ask for a named instrument with a grantor
and a public reference; an explicit record of what it does not settle; a
positive `not-applicable` so that "nobody looked" cannot pass as "does not
apply"; consent not required; and the claim covering every source. What they
establish is that *the data reached us under a published instrument granted by a
depositor, and the participants are unreachable*. That is as true of a data
competition's rules or an archive's access conditions as of CC-BY.

So **`terms-of-use`** is the same basis with a different instrument, carrying a
`terms_of_use: {id, ref, holder}` block and **every guard below, unchanged**.
Note what it is not: `terms-of-service`, three rows up, is a product's terms
accepted by *the data subject*. `terms-of-use` is an instrument between **us and
a depositor**, and like a licence it says nothing about what the participants
were told.

The first case was ASAP: a double-scored essay corpus whose competition rules
say, in as many words, that competitors are *"free to publish summary and
analysis information"* but agree *"not to share, distribute or otherwise make
known any source essays"*. Nothing in that is a licence; everything in it is the
shape the guards were written for. Refusing the value would not have made
anything safer — it would have pushed the author to file it under `licence`,
which is worse, or to abandon a protocol object for a corpus that needs one most.

### The guard, which is the part to preserve

An instrument basis is the only thing in this schema that relaxes another check,
so it is the only thing that can be abused. Five conditions hold it shut, and the
fourth is load-bearing:

| | condition | what it stops |
|---|---|---|
| 1 | `licence:` / `terms_of_use: {id, ref, holder}` | a basis nobody can look up |
| 2 | `secondary_use_caveats` non-empty | a depositor's permission reading as the participants' |
| 3 | `ai_processing_disclosed: not-applicable` | "nobody looked" passing as "does not apply" |
| 4 | **`data.identifiability.collected` is `deidentified` or `aggregate`** | **the whole thing becoming a one-line escape hatch** |
| 5 | `sources_uniformly_governed: true` | one licensed corpus buying the relaxation for every other source in the protocol |

An instrument can carry reuse rights over records a depositor de-identified and
published. No instrument conjures a basis for processing records that still
identify the people in them.

**The block must match the basis, in both directions.** A `terms_of_use` block
sitting under `basis: licence` is refused exactly as a `licence` block under any
other basis is — it names an instrument nothing reads, which is how a record
starts looking more governed than it is. So `lazuli-platform-telemetry`, which collects
`pseudonymised` data, **cannot reach this path however its consent block is
written** — and check 3 independently refuses any release naming it.

### Figures read out of published articles

A model that reads published articles and writes down their results for groups
(means, effect sizes, counts) has processed no participant's data. There is nobody
whose disclosure could be at issue, and check 2 lets such an analysis pass
(maintainer, 2026-12-30). The dataset says so itself:

```yaml
identifiability: aggregate
published_group_results:
  individual_records: false
  article_column: doi
  place_column: table_or_page
  ai_reading: >-
    An AI session read the articles and copied these figures; a second session
    read a third of them again.
```

It holds only when every input of the analysis is such a table, or has no
participants at all. It belongs to one dataset and changes nothing about the
protocol, so learners' records in the same release stay under the ordinary rule. A
study that reports each participant (a single-case design) does not qualify. The
check reads what the release declares: that every row really names its article
and place is for whoever audits the release.

### One value, several instruments

`basis` holds one value and a protocol may govern sources held under different
ones. `learning-graph-structure` 1.0.0 raised this: three sources, held under a
CC-BY-NC licence, a bilateral undertaking with a depositor that is none of the
four enum values, and — for its simulated learners — nothing at all.

The failure is silent. The record validates; nothing is wrong on its face;
something is merely absent. And it is **not symmetric**, which is why condition 5
is an error rather than a note. The value an author reaches for is the one
governing the corpus doing the most work, and that is usually the *permissive*
one; the instrument left out is usually the *restrictive* one, because
restrictive arrangements attach to data somebody was careful about. In the
protocol that raised this, the licence describes an adult commercial corpus while
the omitted undertaking governs a **school-age** one and is the tightest
constraint in the document. A reader who checks `consent.basis` and stops has read
the weakest constraint and missed the strongest — the inversion of what a consent
field is for.

```yaml
consent:
  basis: licence
  sources_uniformly_governed: false
  additional_bases:
    - source: the second corpus
      basis: not-established
      note: >-
        A bilateral undertaking with the depositor — analysis only, no
        redistribution. Narrower than any licence and not one of the four values.
```

Declaring `false` is honest and it **costs the relaxation**: condition 5 fails, so
an analysis declaring `ai_processing: true` must satisfy the ordinary rule. That is
the intended outcome rather than a penalty. The relaxation is a claim about every
source a release analyses, and a protocol governing several arrangements has made
it about one of them. The fix for a protocol that needs both is to **split it**, so
each covers one arrangement and each can say something true about all of its data.

**If you change the licence conditions, that is the property to verify you have
kept.** The fixture at `research/protocols/example-open-corpus-secondary-use/`
carries the mutation list in its header, and
`research/releases/example-open-corpus-benchmark/` exercises the passing path in
CI so that a change making the basis never hold would be caught. That release
deliberately carries no `evidence:` — it is a governance fixture, and the
spaced-review fixture is the one that demonstrates the evidence chain.

**The other three bases change nothing** *except that they now require
`sources_uniformly_governed` too* — the question of whether one value covers
everything is not special to licences, and only the answer's consequence is.
`participant-consent`, `terms-of-service`, `not-established` and an absent `basis`
all behave exactly as before: check 2 demands `ai_processing_disclosed: true` and nothing else will do.
The field is optional for that reason — requiring it would invalidate protocols
frozen before it existed, and those files are immutable by construction.

---

## Reconciling with the row-level gate in learning-engine-ai-frontend

The Lazuli learning-observation pipeline (`experiments/learning-graph/` in
`learning-engine-ai-frontend`) independently arrived at the same rule this layer
enforces, at a different grain. `report/gate.py` reads the compiled rows and
refuses publication; the check here reads the protocol and refuses a release.

**They are not redundant, and both are needed.** A protocol can permit
publication while the actual rows carry no recorded basis; the rows can all be
clean while the protocol never authorised publishing. Two gates at two grains
catch two different failures.

Its reasoning on `product_terms` is worth quoting, because it is the same
conclusion reached independently in another repo:

> a product privacy policy is a basis for operating the product, not for
> publishing findings about its users as research; an ethics review at analysis
> time cannot cure it

**Both mismatches are now settled, and only one of them was a collision.**

**`pseudonymised` was a real collision, and this layer moved.** The pipeline said
`pseudonymised`, this layer said `pseudonymous`, one concept with two spellings
across two repos — a join that breaks silently. This side conceded because it is
the cheaper and the more correct side to move: ~21 occurrences in unmerged files
here against 16 across six files there, including a published JSON schema, eight
test assertions and compiled Parquet; and GDPR's own term of art is
"pseudonymisation" (Art 4(5)), so the participle is the closer word. Conceding on
your own side is not the same act as changing the other repo by fiat.

**The two `source_type` fields were never a collision, and calling them one was
wrong.** They answer different questions. The pipeline's says what produced a
**row** — `human`, `synthetic`, `research`, `reconstructed`. This layer's says
what **kind of record** it is — `research`, `runtime-learner-data`,
`synthetic-simulation`, `llm-proposed`, `platform-experiment`. Only `research` is
the same value in both, and `human` maps to *either* `runtime-learner-data` or
`platform-experiment` depending on whether the release assigned conditions —
which a row cannot know, because that is a property of the investigation. So
renaming either side would destroy information. The answer is a mapping.

The identifiability scales only partly overlap too, for the same reason: the
pipeline's `identifiable` (could be identified) is not this layer's `identified`
(is), and its `anonymous` is not `deidentified`.

**So the crosswalk is code, not a table in a document.** A crosswalk in prose
rots; `scripts/check_research.py --crosswalk` prints it and **exits 1 the moment
the other side grows a value nothing maps**:

```
identifiability — pipeline row value -> this layer's protocol value
  synthetic     -> not-applicable   direct
  anonymous     -> deidentified     read DOWN: the pipeline's own schema disclaims
                                    `anonymised` as a term of art it does not meet
  aggregate     -> aggregate        direct
  pseudonymised -> pseudonymised    direct
  identifiable  -> identified       read UP: for a ceiling, over-stating
                                    identifiability is the harmless direction

source_type — pipeline row value -> this layer's record kind
  human         -> None             the row cannot say; read the release's
                                    research_design and pass assigned_conditions
  synthetic     -> synthetic-simulation
  research      -> research
  reconstructed -> runtime-learner-data   the reconstruction belongs in the
                                          observation's extraction_method
```

Where the scales differ the mapping is deliberately **conservative** — it
resolves toward the more identifiable reading, because the value feeds a
publication ceiling and the safe error is refusing a release that could have been
allowed. `None` means *the row does not determine this*, which is why these are
functions rather than dict lookups at the call site.

Two further things the pipeline holds that this layer does not, deliberately:

- **Per-row governance.** `RawAttempt` carries `identifiability`, `consent_basis`,
  `age_band` and `jurisdiction` on *every row*, because a dataset can mix bases
  and a protocol-level statement cannot express that. A protocol states the
  rules; the rows state what was actually captured under them. Neither replaces
  the other, and a release drawing on mixed rows needs both checks to pass.
- **Publication *kind*.** The gate retitles rather than blocks a fully synthetic
  dataset — it cannot carry findings about learners because there are no learners
  in it, but it can be an honest instrument report. This layer has no equivalent
  and does not need one yet: `provenance.source_type` on the evidence already
  tells a consumer what it is holding.

---

## Review

A structured contribution that interrogates a research object. **Not a comment,
and not peer review in the journal sense.**

```yaml
schema_version: 1

review:
  id:                  # == the filename
  created_at:          # required
  review_type:         # required — extensible controlled vocabulary:
                       # question methodological_concern statistical_concern
                       # governance_concern verification reanalysis replication
                       # boundary_condition practice_report theoretical_alternative
                       # supporting_evidence contradictory_evidence response

  target:              # required — reviews attach THROUGHOUT the graph
    kind:              # protocol | release | evidence | claim | review | issue
                       # | analysis | dataset
    ref:
    version:           # required for protocol and release targets

  assertion:           # required — one sentence, what this contribution asserts
  rationale:           # required — the argument for it, kept separate
  supporting_artifacts: [{kind, title, location, note}]
  evidence: [{kind, ref, note}]

  author:
    id:                # required — a STABLE contributor id
    basis: [...]       # required, non-empty — what GROUNDS this contribution
    identity_state:    # public_verified_identity | verified_pseudonym
                       # | unverified_identity  (claimed, never verified here)
    stated_affiliation: disclosure:

  issues: [issue-id]   # the problem(s) this is an instance of
  assessment: {...}    # properties of FORM — see below
  moderation: [{...}]  # conduct, never correctness — see below
  withdrawn: {at, reason}   # the only permitted self-edit
```

**No institution, academic rank, degree or publication history is required,
requested, or able to gate whether a contribution exists.** What differs between
contributions is `author.basis` — *what grounds this contribution*, a property of
the **contribution** and not of the person. The same reviewer writes one review
having reproduced the analysis and another having only read the release, and
those are not equally grounded:

```
reproduced-the-analysis   reanalysed-the-data      ran-a-replication
read-the-release          read-the-protocol        read-the-artifacts
practitioner-in-this-setting                       participant-in-this-research
domain-expertise-stated   methodological-expertise-stated
automated-check           other
```

`domain-expertise-stated` is named `stated` because that is all this layer can
honestly record. Nothing scores, weights or ranks a basis.

**A review is not evidence.** It may *introduce* evidence; the evidence then
bears on the claim, through `observations/.../appears_in[].bearing`. A review
carrying its own `bearing:` is **rejected by the validator** — a second,
incompatible positive/negative axis is exactly what must not exist.

### Fields the schema refuses by name

`positive`, `approved`, `helpful_votes`, `votes`, `score`, `reputation`,
`credentials`, `bearing` — each one fails validation with the reason. A field
that records agreement or popularity makes those things readable as validity,
and once one release writes it, every consumer has to decide what it means. The
refusal is enforced rather than requested so it survives the first person who
thinks a vote count would be handy.

### `assessment` — form, not favour

```yaml
assessment:
  target_specific: true          # true | false | unassessed
  rationale_present: true
  evidence_present: false
  independently_reproduced: unassessed
  duplicate_of: null             # a review id, never a merge
  assessed_by: assessed_at: note:
```

Every field is checkable by a machine looking at the object and the graph, which
is the point: **form is what automation may judge, and truth is not.** A future
prominence calculation can read specificity, evidence supplied, reproduction,
independent confirmation and non-duplication. None of them records whether
anybody agreed. They are author-entered today and expected to become computed —
which is why each is a tri-state: `unassessed` says nobody has evaluated this,
which is not the same as evaluating it as false.

Adding a field here that records *reception* rather than *form* fails
validation, by the same mechanism as the refused fields above.

### `moderation` — conduct, never correctness

```yaml
moderation:                      # a LIST: a history that can be overwritten is not a record
  - state: limited               # visible | limited | withheld
    reason:
      code: personal_attack      # a CLOSED set of conduct categories
      policy: <policy id>        # the rule it was taken under, so it can be argued with
    decision: {mechanism, at, note}   # automated | human | automated-then-human
    appeal: {status}             # none | requested | upheld | overturned
```

The reason codes are `spam personal_attack harassment threat impersonation
privacy_violation off_topic duplicate_submission illegal_content
other-conduct`. **There is no code meaning "wrong", "unfounded", "hostile to the
authors" or "disagrees with the release"** — so suppressing a critique on the
merits requires inventing a code the schema does not have, and fails.

`withheld` never means deleted. The object stays with its assertion readable;
what changes is prominence, and the reason, the policy, the mechanism and the
appeal state stay attached forever.

**Does ModerationDecision deserve its own object?** Not yet: a decision is only
ever about one review, so a list on the review holds the same information with
one fewer file to join. It would earn its own object the moment one decision can
cover many contributions, or an appeal acquires its own history.

**A malformed submission never becomes a review at all.** `assertion` and
`rationale` are required, and the target must resolve — so a bare "interesting
study" or an insult with no assertion fails at the door. That is a form check,
not moderation: moderation is for a *well-formed* contribution whose conduct is
a problem. This is what makes open review expensive to spam without making it
gated.

---

## Issue — one problem, however many people found it

The object that keeps open review from becoming a hundred repetitive comments.

```yaml
schema_version: 1

issue:
  id: created_at:
  category:            # statistical_assumption design_confound measurement_validity
                       # data_quality reporting_gap reproducibility generalisability
                       # governance interpretation other
  target: {kind, ref, version}    # a clearly identified object; NOT always a release
  summary:             # required
  state:               # open | unresolved | resolved | withdrawn

  raised_by: [review-id, ...]     # required, non-empty; ORDERED BY FIRST APPEARANCE
  supporting: [...]
  disputing: [...]                # kept permanently, whatever the resolution says
  response: [...]

  resolution:          # required when state is resolved
    outcome:           # confirmed | partially_confirmed | not_supported
                       # | superseded | cannot_be_determined
    explanation:       # required
    decided_by:        # required — a position held by somebody, not a platform verdict
    at:
    resulting_release: {ref, version}
```

Without this object, eighteen people independently noticing one statistical
defect produce eighteen unlinked reviews: nothing can tell they are one problem,
prominence has to be computed from volume, and the person who said it first is
indistinguishable from the seventeenth. With it, `--issues` prints:

```
resolved    time-on-task-not-held-constant
            release example-spaced-review-scheduling@1.0.0 [design_confound]
            2 independent identification(s), 1 supporting, 1 disputing, 1 response(s)
            first identified by 2026-09-11-spacing-confounded-with-total-time (2026-09-11)
            resolution: confirmed (asserted by claude/unspecified) -> …@1.1.0
```

**A resolved criticism stays in the record.** The reviews that raised it stay
listed, the objections stay listed, and a later review may target the issue
again. `resolution` is an assertion by a named author like any other — which is
why `decided_by` is required, and why `not_supported` and `confirmed` sit in one
vocabulary rather than one being an absence of the other.

**The aggregation edge may be written from either end.** A reviewer who knows
they are piling onto a known problem writes `issues:` on their review; a later
process that *notices* eighteen reviews are one problem writes `raised_by` on the
issue. The issue side is authoritative — so post-hoc aggregation needs no edit to
anybody's review — and where both ends are written, validation requires them to
agree.

**Two independent identifications are not a duplicate.** `assessment.duplicate_of`
names an earlier review without merging into it, so the later contributor keeps
their own object, author and date. Recording an independent re-identification as a
duplicate would erase the independence that makes two identifications worth more
than one.

---

## The adversarial test

The commissioning brief's worked example, walked through the model. LDA publishes
a release making a claim; within 24 hours 40 people say "interesting study", 18
independently notice the same statistical problem, 3 post insults, 2 supply
executable reanalyses, a famous professor says the methodology is fine with no
analysis, an unknown graduate student explains rigorously why it is not, the
authors respond, a week later they agree the student was right, a new release
changes the estimate, and six months later another team replicates the corrected
finding.

| what happens | how it is represented |
|---|---|
| 40 × "interesting study" | Never become objects. `assertion` and `rationale` are required and the target must resolve, so nothing with no assertion validates. |
| 18 independent identifications | 18 reviews, one `Issue`, `raised_by` ordered by arrival. Attribution for all 18 survives; the first is identifiable. |
| 3 insults | Either fail the form check (no assertion), or — if well-formed and abusive — carry a `moderation` entry with a conduct code, a policy, a mechanism and an appeal. Nothing is deleted. |
| 2 executable reanalyses | `review_type: reanalysis`, `supporting_artifacts` naming code at a commit against a published dataset hash, `assessment.independently_reproduced: true`, listed in `issue.supporting`. |
| famous professor, no analysis | A review like any other. `assessment.evidence_present: false` sits beside the reanalysis that has it. No field lets the eminence outrank the evidence; `identity_state` is read by nothing. |
| unknown graduate student, rigorous | Same object, same fields, `basis: [reanalysed-the-data]`. No credential is required for it to exist or to be inspected. |
| authors respond | `review_type: response` targeting the issue. Not a privileged reply slot, and it does not close the issue by existing. |
| authors agree the student was right | `issue.resolution.outcome: confirmed`, `decided_by` naming who asserts it. The dispute stays listed. |
| new release changes the estimate | A new *file*, 1.1.0, `addresses: [{kind: issue, …}]`. 1.0.0 is untouched, and so is the evidence record it produced — the superseded estimate remains readable beside the corrected one, both bearing on the same claim with different `bearing` values. |
| independent replication, 6 months later | Its own release, its own evidence, and a `review_type: replication` linked to the issue as supporting. A replication is **both** a release and a relation, and the model does not force a choice. |

No editor adjudicates anything; no credential is weighted; no criticism is
buried; spam never becomes an object; the historical disagreement is a file; and
the first identifier keeps their attribution.

**A contributor's history is derivable and must never be stored.** "Eleven
methodological concerns later confirmed, two not supported, four reproducible
reanalyses" is a traversal of `author.id → reviews → issues → resolution
outcome`. `reputation` is a refused field for exactly that reason: a stored copy
is a second version of the graph that nothing can check.

---

## Presentation is out of scope

A release is not a paper. The same object should eventually render as an
interactive report, a conventional article, a PDF, a practitioner summary, a
methods report, a visualization, a notebook, a talk, an AI conversation, an API
response or a machine-readable evidence package. `artifacts:` lists the
renderings that happen to exist and is indifferent to which. Nothing in this
schema describes typography, APA formatting or citation presentation.

---

## Tools

```bash
python3 scripts/check_research.py                     # validate; exit 1 on any problem
python3 scripts/check_research.py --summary           # what is in the layer
python3 scripts/check_research.py --issues            # issues, their state and provenance
python3 scripts/check_research.py --why <claim-slug>  # the traversal
python3 scripts/check_research.py --deviations <study-id>   # plan vs report
python3 scripts/check_research.py --stub-study <study-id>   # a plan skeleton
python3 scripts/lint.py --type research               # the same checks, in CI
```

`--why` is the acceptance test run as a command: *why does the wiki believe this
claim* — answered by walking

```
claim <- evidence <- analysis <- dataset <- release <- protocol
```

from the records alone, reading no prose, and printing what is contested at every
level. It names any record whose `provenance.source_type` is not `research`
loudly, so a simulation, a runtime telemetry record or a model's proposal can
never be mistaken for a published finding at a glance.

---

## The fixture

One synthetic chain, marked at every level (`source_type:
synthetic-simulation`, `SYNTHETIC` in every title and header comment):

```
research/protocols/example-platform-learning-telemetry/1.0.0.yaml
research/releases/example-spaced-review-scheduling/1.0.0.yaml
research/releases/example-spaced-review-scheduling/1.1.0.yaml
observations/example-spaced-review-2026.yaml            (evidence from 1.0.0)
observations/example-spaced-review-2026-adjusted.yaml   (evidence from 1.1.0)
research/reviews/  5 reviews
research/issues/time-on-task-not-held-constant.yaml
claims/spaced-practice-improves-long-term-retention.md  (UNCHANGED)
```

**The claim page is deliberately untouched.** The evidence names it with a
`bearing` and no `anchor`, so the edge exists and nothing fabricated appears in a
real claim's `## Evidence` section. That is also the general rule, not a fixture
workaround: evidence arriving does not promote itself into an argument.

---

## Two rules that hold across every file here

**A `TODO` anywhere fails validation, comments included.** `--stub` had always
promised this and delivered two-thirds of it: a marker in an enum or a date
field failed on its own shape, but one in FREE TEXT validated clean — verified
by injecting one into `outcome.source_language` and watching the whole store
report zero. Free text is where a stub puts most of its markers, and on a plan
it is where `disconfirming_result` lives. A skeleton committable with its
prediction still unwritten is worse than no skeleton, because it looks
registered. Scanned over raw file text, so a `# TODO: revisit` comment counts —
that record is unfinished too.

**Dates are validated as dates.** Every date field accepted any string until a
draft protocol was written with `effective_from: "NOT ESTABLISHED"` and
validated clean. These dates are load-bearing — `effective_from` decides which
version governs a window, and orders a plan against the release reporting it —
so prose in place of a date makes both unanswerable while still reporting zero.
A field whose date is not yet known is not yet fillable. PyYAML's own timestamp
constructor also raises a bare `ValueError` on an impossible date, which used to
crash both checkers with a traceback instead of reporting one file; both loaders
now catch it.

---

## Deliberately unresolved

Left open until there are real releases to learn from:

- **Whether `Analysis` and `Dataset` become first-class objects.** Today they are
  declared inside a release and addressed as `<release-id>/<version>/<local-id>`,
  which is enough to target a review at one. They would earn their own files when
  one dataset is shared across releases, or when an analysis is re-run
  independently of the release that declared it.
- **Whether `deviations:` belongs in the protocol file or an append-only log.**
- **`ModerationDecision` as its own object.**
- **The review-type vocabulary.** `methodological_concern` and
  `statistical_concern` overlap; which distinctions reviewers actually draw is
  something to learn from reviews, not to decide now.
- **Who may assert an issue `resolution`, and whether an issue can have
  competing resolutions.** Today it is one block with a `decided_by`.
- **How `bearing` interacts with living synthesis.** A pooled estimate over rows
  whose edges disagree in direction is a question this schema keeps answerable
  and does not answer.
- **Identity verification, reputation, ranking, voting, notifications,
  moderation services and AI classifiers** — none of them, deliberately. The
  objects are shaped so each can be added later without a migration.
