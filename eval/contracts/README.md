# Contract views (issue #715 pilot)

A **contract view** is a reviewed, typed projection of one wiki page for agent reasoning: the brief slots a
page asks for, the candidate actions with their entry guards, the evidence each cites and the scope that evidence
covers, the workflow exits, and the rival explanations a probe could separate. It is **not a source of truth**.
The page stays canonical, nothing is written into frontmatter, and the existing design-spec grammar stays
authoritative for instantiated designs. Every filled slot, action, constraint and diagnosis quotes the page under
a named heading, or says it is `unfilled`, an `assumption` or `not-elicited`.

| File | Page | Briefs |
|---|---|---|
| `worked-examples.yaml` | [patterns/worked-examples](../../patterns/worked-examples.md) | full, withheld, able learner (opposing), intermediate (outside the cited scope) |
| `mastery-learning.yaml` | [patterns/mastery-learning](../../patterns/mastery-learning.md) | full, self-paced (opposing), withheld |
| `formative-assessment.yaml` | [patterns/formative-assessment](../../patterns/formative-assessment.md) | full, no feedback (opposing), withheld, no next action |

All three are `review.status: unreviewed`: drafted by an agent from the page, to be read by a person before
anything beyond the tests relies on them.

## What the view does

`scripts/contract_view.py` reads a fixture and:

- **validates it against the live page**: each quotation is on the page under its heading (compared on what a
  reader sees, link targets and emphasis removed), each slot names a dimension and field of
  [`evidence-dimensions.json`](../../evidence-dimensions.json) and uses its controlled values unless marked
  `local: true`, each evidence reference is a claim this page cites with that marker under that heading (a
  citation on another page, or on a same-named page of another kind, does not transfer), and a contrast declared
  causal rests on causal or meta-analytic evidence. A page changed since the fixture's `revision` is a warning to
  re-read it.
- **evaluates guards over a partial brief** with four values: true when the guard holds for every admissible
  completion, false when for none, unknown when for some, inconsistent when there is no admissible completion.
  Unknown is never filled with a typical value.
- **returns a decision record** per action: `refuse` (a normative constraint fails, or the brief is
  inconsistent), `excluded`, `elicit` (with the slots to ask for), `untested-default` (eligible, and the page labels
  the branch untested, whatever evidence lies near it), `extrapolated` (eligible, but no cited evidence's scope
  covers the brief) or `evidence-supported-in-scope`. Eligibility is not benefit, an in-scope reference is not
  policy optimality, and a met local criterion is not mastery.
- **checks composition**: for A then B, every output record A's exit can produce must satisfy B's entry
  predicate. Worked examples' met exit feeds mastery learning's parallel recheck; an answer with solution hints,
  or with the help actually used unknown, does not.
- **checks an instance**: a design `D = P(x, θ)` must realize this view, serve a principle the page links, bind
  every slot its chosen action reads to one value, and give a reason for each departure.

```bash
python3 scripts/contract_view.py --check
python3 scripts/contract_view.py --decide worked-examples withheld-brief
python3 scripts/contract_view.py --compose worked-examples:met_local_criterion mastery-learning
python3 scripts/test_contract_view.py        # in CI
```

## What the pilot found on the pages

Recorded in each fixture's `gaps:` and left unknown rather than invented:

- **No stop rule** for the reobserve loop on worked examples or formative assessment; the fixtures say
  `nontermination_possible: true`. Mastery learning states one (the attempt or time limit).
- **No dose** on worked examples (how many pairs, how long a segment) and no fading threshold, which the page
  says one success cannot establish.
- **No cut score** on mastery learning, by design: it is a local, justified decision.
- **One non-identification** stated by the page itself: mastery learning's "passes the gate, then fails the next
  unit" has three rivals that one observation does not separate.

## The follow-up review (issue #717)

Optional fields, so every earlier fixture and draft stays valid; [REVIEW-717.md](REVIEW-717.md) says what was
already covered, what was added and what the pages still leave open.

- **Premises.** A slot says what kind of premise it is (`premise: constraint | context | observation | choice`),
  and a brief may say where each value came from (`provenance: observed | elicited | public-default | assumption`).
  A value on an observation slot that nobody observed is set aside: it can fill a proposal, never settle a hard
  guard. An unresolved guard returns its inclusion-minimal sufficient premise sets (minimal by inclusion, not
  cheapest; several may exist) and one completion compatible with the brief under which it fails.
- **Roles.** An action may say what it does (`roles: instructional | informational | evidential`) and what it
  reads (`observation: {reads, when: before | during | after, reactive}`); a reactive read, such as a retrieval
  attempt, is declared rather than assumed neutral.
- **Composition without composed claims.** A view may name the fields its criterion must match
  (`criterion.match`). `compose` reports the workflow check and, separately, whether a criterion claim carries:
  matched, unknown (ask for a bridging observation) or mismatched. A `history_dependent` action does not take a
  fixed-sequence or standalone contrast as evidence for the adaptive policy.
- **Menu and edits.** `menu()` lists the feasible candidates with their comparators, scope, missing inputs, the
  provenance of what they read, roles, exits and open rivals: alternatives, not a ranking. `consequences()` says
  what a brief edit does to the evidence each action can use, and what would restore it; an edit to a field
  nothing reads changes nothing.
- **Stopping.** `loop.stops` names why a loop may stop (`no-decision-change`, `sufficient-evidence`,
  `budget-or-consent`, `advance-with-gap`), each quoting the page; a page with no stop rule keeps
  `nontermination_possible`.

```bash
python3 scripts/contract_view.py --menu worked-examples withheld-brief
python3 scripts/contract_view.py --edit worked-examples full-brief timing=delayed
```

## Beyond the three pilots

Every converted principle and pattern page gets a view drafted by `scripts/draft_contracts.py` (maintainer,
2026-12-19): one model drafts it from the page, and it is kept only when it passes the fixture tests and a second
model finds every item faithful to its quotation. These carry `drafted_by` and stay `review.status: unreviewed`.
A page that fails gets none and is listed in `drafting.ndjson`; `--stale` (run in every batch) re-drafts a view
whose page has moved on, or removes it.

## Not done, on purpose

No content migration, no new claim, no structured storage on pages, no new dependency. A change to the spec's
pattern grammar belongs to learning-design-spec.
