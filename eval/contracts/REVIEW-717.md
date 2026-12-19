# Review of the three contract views against issue #717

One read-only regression and review pass on `worked-examples`, `mastery-learning` and `formative-assessment`,
reading each view against its public page (2026-12-19). No page, claim or frontmatter changed. Every check below
is a test in `scripts/test_contract_view.py` (class `Issue717`, and the earlier classes where it was already
covered). The views remain `review.status: unreviewed`; the maintainer chose not to hold them for a person's
reading (2026-12-19).

## Already covered before this pass

| #717 asks | Where |
|---|---|
| Unknown, inconsistent, false and true kept apart; unknown never filled with a typical value | `evaluate()`; `test_unknown_brief_elicits_and_contradictory_brief_refuses` |
| A conflicting brief refuses | the same test |
| An untested branch stays untested even with nearby evidence | `test_untested_branch_stays_untested_with_evidence_in_scope` |
| Evidence outside its scope is extrapolated, not supported | `test_unsupported_transport_is_labelled_extrapolated`, `test_immediate_evidence_does_not_cover_a_delayed_target` |
| Unknown or solution-assisted aid cannot pass the mastery recheck; a permitted access aid can | `test_unknown_or_assisted_aid_cannot_pass_the_mastery_recheck`, `test_admissible_composition_worked_examples_then_mastery_recheck` |
| A limit exit is not criterion met | `test_limit_exit_carries_no_criterion_into_composition`, `test_failure_route_cannot_assert_the_criterion` |
| A rival is diagnosed only when the read can discriminate it; otherwise non-identification | `test_non_identification_is_reported_not_diagnosed` |
| A read with no usable next action is refused (formative) | `test_normative_constraint_refuses_an_otherwise_supported_action` |
| A loop with no stop rule says so | `test_loop_without_a_stop_is_refused` |

## Added in this pass

1. **Premises and counterexamples.** Slots carry `premise` (constraint, context, observation, choice); briefs may
   carry `provenance`. An elicited, defaulted or assumed value on an observation slot is set aside for a hard guard
   (`test_an_assumed_or_defaulted_observation_does_not_settle_a_hard_guard`), while a default may fill a choice
   slot (`test_a_default_may_fill_a_choice_slot`). An unresolved guard returns its inclusion-minimal sufficient
   premise sets and a counterexample (`test_unknown_guard_returns_minimal_sufficient_premises_and_a_counterexample`).
   No numerical bound is computed anywhere.
2. **Roles of activities and observations.** `roles` and `observation` on actions. Worked examples gains
   `elicit-first-attempt` (informational and instructional; a reactive read before the action, quoting "Record its
   learning exposure"); the mastery recheck and the formative recall check are declared reactive. The same response
   under a different expertise label keeps the same guard and changes only the evidence scope
   (`test_same_response_different_evidence_scope`).
3. **Composition without composed claims.** `compose()` now reports `claims.transport` beside the workflow verdict.
   Worked examples' met exit feeds the mastery recheck as a workflow (`true`) but its criterion does not carry,
   because the exit records no target or horizon (`unknown`: a bridging observation is needed). A matched record
   carries; a repeated-item record is `mismatched`; a limit exit carries nothing. A `history_dependent` action does
   not take a fixed-sequence contrast as evidence for an adaptive policy.
4. **Menu and edit consequences.** `menu()` and `consequences()`. Moving the worked-examples brief from an immediate
   to a delayed check drops `worked-example-problem-sequences` (immediate scope), keeps the full-versus-completion
   claim, and names `timing: immediate` as what would restore it; changing `aids_defined`, which nothing reads,
   changes nothing.
5. **Stopping.** `loop.stops` by kind. Mastery learning states three (on criterion, at the agreed limit, advance
   with the gap recorded and re-probed at the next unit); worked examples and formative assessment state none and
   keep `nontermination_possible`.

## Source-backed gaps that remain (recorded, not invented)

- **Worked examples:** no stop rule or attempt budget for the reobserve loop; no dose; no fading threshold (the
  page says one success cannot establish one); the exit does not say which criterion fields it records, so a later
  criterion cannot rely on it.
- **Mastery learning:** no cut score (a local decision, by design); no rule for stopping *diagnosis* before the
  gate (the table's probes have no "enough information" condition).
- **Formative assessment:** no stop rule or cycle limit; the contingent next action is a history-dependent policy
  that the cited syntheses do not test as such; no statement of which reads are reactive beyond the recall check.

## Proposed authoring clarifications, for the maintainer

These would let a view quote a page instead of recording a gap. They are proposals only; no page was edited.

1. In `## Sequence and conditional policy`, one sentence naming the stop rule for the reobserve loop, or saying
   that none is set and why.
2. In the final reobserve step, the criterion fields the response is recorded under (task, aids actually used,
   rubric, horizon), so a following pattern can tell whether the criterion carries.
3. Where a step is a retrieval or another reactive read, saying so beside it, so the read's learning effect is not
   mistaken for a neutral measurement.
