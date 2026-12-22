#!/usr/bin/env python3
"""Tests for contract_view.py (issue #715): the positive and negative cases the issue lists, every guard shown
failing as well as succeeding (learning-design-spec decision 0006). The three real fixtures in eval/contracts/
are read from the live pages; the page-identity cases use a small synthetic wiki in a temporary folder.

    python3 scripts/test_contract_view.py
"""
import copy
import json
import itertools
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import contract_view as CV  # noqa: E402

ROOT = CV.WIKI_ROOT
FIXTURES = {cid: CV.load(cid) for cid in CV.all_ids()}


def brief(contract, bid):
    return next(b for b in contract["briefs"] if b["id"] == bid)


class RealFixtures(unittest.TestCase):
    def test_fixtures_validate_against_live_pages(self):
        for cid, c in FIXTURES.items():
            errs, _ = CV.validate(c)
            self.assertEqual(errs, [], cid)

    def test_briefs_meet_their_expectations(self):
        for cid, c in FIXTURES.items():
            for b in c["briefs"]:
                got = {k: v["category"] for k, v in CV.decide(c, b)["actions"].items()}
                for k, want in b.get("expect", {}).items():
                    self.assertEqual(got[k], want, f"{cid}.{b['id']}.{k}")

    def test_every_guard_can_fail_and_succeed(self):
        for cid, c in FIXTURES.items():
            for aid, a in c["actions"].items():
                slots = sorted(CV.pred_slots(a.get("guard")))
                outcomes = {CV.holds(a["guard"], dict(zip(slots, combo)))
                            for combo in itertools.product(*(c["slots"][s]["domain"] for s in slots))}
                self.assertEqual(outcomes, {True, False}, f"{cid}.{aid}")

    def test_each_fixture_has_opposing_briefs_and_a_withheld_one(self):
        for cid, c in FIXTURES.items():
            ids = [b["id"] for b in c["briefs"]]
            self.assertGreaterEqual(len(ids), 3, cid)
            self.assertIn("withheld-brief", ids, cid)


class Positive(unittest.TestCase):
    def test_typed_source_reference_round_trips(self):
        for ref in ["pattern/worked-examples#Sequence and conditional policy", "principle/mastery-learning",
                    "claim/worked-example-problem-sequences#van-gog-2011"]:
            self.assertEqual(CV.format_ref(CV.parse_ref(ref)), ref)

    def test_evidence_traces_to_a_claim_the_page_cites_with_that_marker(self):
        c = FIXTURES["worked-examples"]
        ev = c["actions"]["full-example-then-problem"]["evidence"][0]
        sec = CV.sections(CV.page_path(c["view"]).read_text(encoding="utf-8"))[ev["anchor"]]
        self.assertIn(f"(../claims/{ev['claim']}.md) [{ev['marker']}]", sec)
        self.assertTrue((ROOT / "claims" / f"{ev['claim']}.md").exists())

    def test_eligible_candidate_names_its_scope_and_next_observation(self):
        c = FIXTURES["worked-examples"]
        row = CV.decide(c, brief(c, "full-brief"))["actions"]["full-example-then-problem"]
        self.assertEqual(row["category"], "evidence-supported-in-scope")
        self.assertEqual({r["claim"] for r in row["in_scope"]},
                         {"worked-example-problem-sequences",
                          "lower-prior-knowledge-learners-score-higher-with-full-than-completion-worked-examples"})
        self.assertTrue(row["next_observation"])

    def test_bounded_instance_realizes_the_pattern_and_serves_its_principle(self):
        c = FIXTURES["worked-examples"]
        design = {"realizes": "pattern/worked-examples", "serves": "principle/worked-examples",
                  "action": "full-example-then-problem",
                  "bindings": {"task_structure": "structured", "example_checked": "checked", "first_response": "weak-reasoning"},
                  "departures": [{"what": "two pairs instead of four", "reason": "a 30-minute session"}]}
        self.assertEqual(CV.instantiate(c, design), [])

    def test_admissible_composition_worked_examples_then_mastery_recheck(self):
        r = CV.compose(FIXTURES["worked-examples"], "met_local_criterion", FIXTURES["mastery-learning"])
        self.assertEqual(r["verdict"], "true")

    def test_every_evidence_supported_action_reobserves(self):
        for cid, c in FIXTURES.items():
            for aid, a in c["actions"].items():
                self.assertTrue(a.get("next_observation"), f"{cid}.{aid} names no next observation")


class Negative(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def wiki(self, pages):
        """A tiny wiki: evidence-dimensions.json, a claim, and the given pages."""
        shutil.copy(ROOT / "evidence-dimensions.json", self.tmp / "evidence-dimensions.json")
        for folder in ("claims", "patterns", "elements", "principles"):
            (self.tmp / folder).mkdir()
        (self.tmp / "claims" / "c1.md").write_text("---\ntype: claim\nsources:\n  - id: a\n    kind: review\n---\n# C1\n")
        for rel, text in pages.items():
            (self.tmp / rel).write_text(text)
        return self.tmp

    def contract(self, view="pattern/p", **extra):
        c = {"contract": "t", "view": view, "role": "operation", "review": {"status": "unreviewed"},
             "slots": {"s": {"dimension": "outcome", "field": "timing", "domain": ["immediate", "delayed"],
                             "source": {"anchor": "Sec", "quote": "check later"}}},
             "actions": {"a": {"status": "evidence-supported", "guard": {"slot": "s", "in": ["delayed"]},
                               "source": {"anchor": "Sec", "quote": "check later"},
                               "evidence": [{"claim": "c1", "marker": "+W", "anchor": "Sec", "contrast": "descriptive"}]}},
             "briefs": []}
        c.update(extra)
        return c

    PAGE = "---\ntype: pattern\n---\n# P\n\n## Sec\n\nWe check later. See [C1](../claims/c1.md) [+W].\n"

    def test_citation_on_a_same_named_page_does_not_transfer(self):
        root = self.wiki({"patterns/p.md": self.PAGE, "elements/p.md": "---\ntype: element\n---\n# P\n\n## Sec\n\nWe check later.\n"})
        self.assertEqual(CV.validate(self.contract(), root)[0], [])
        errs, _ = CV.validate(self.contract(view="element/p"), root)
        self.assertTrue(any("does not transfer" in e for e in errs), errs)

    def test_quote_that_is_not_on_the_page_fails(self):
        root = self.wiki({"patterns/p.md": self.PAGE})
        c = self.contract()
        c["slots"]["s"]["source"]["quote"] = "check much later"
        self.assertTrue(any("quote not found" in e for e in CV.validate(c, root)[0]))

    def test_descriptive_evidence_cannot_be_declared_causal(self):
        root = self.wiki({"patterns/p.md": self.PAGE})
        c = self.contract()
        c["actions"]["a"]["evidence"][0]["contrast"] = "causal"
        self.assertTrue(any("declared causal" in e for e in CV.validate(c, root)[0]))

    def test_invalid_source_role_reference(self):
        with self.assertRaises(ValueError):
            CV.parse_ref("lesson/worked-examples")
        root = self.wiki({"patterns/p.md": self.PAGE})
        self.assertTrue(CV.validate(self.contract(view="lesson/p"), root)[0])

    def test_mixed_evidence_cannot_become_an_unconditional_rule(self):
        root = self.wiki({"patterns/p.md": self.PAGE.replace("[+W]", "[~W]")})
        c = self.contract()
        c["actions"]["a"]["guard"] = {}
        c["actions"]["a"]["evidence"][0]["marker"] = "~W"
        self.assertTrue(any("unconditional" in e for e in CV.validate(c, root)[0]))

    def test_a_guard_that_cannot_fail_is_refused(self):
        root = self.wiki({"patterns/p.md": self.PAGE})
        c = self.contract()
        c["actions"]["a"]["guard"] = {"slot": "s", "in": ["immediate", "delayed"]}
        self.assertTrue(any("always true" in e for e in CV.validate(c, root)[0]))

    def test_loop_without_a_stop_is_refused(self):
        root = self.wiki({"patterns/p.md": self.PAGE})
        self.assertTrue(any("loop" in e for e in CV.validate(self.contract(loop={}), root)[0]))
        self.assertEqual(CV.validate(self.contract(loop={"nontermination_possible": True}), root)[0], [])

    def test_failure_route_cannot_assert_the_criterion(self):
        root = self.wiki({"patterns/p.md": self.PAGE})
        c = self.contract(exits={"limit": {"kind": "time_or_attempt_limit", "asserts_criterion": True}})
        self.assertTrue(any("cannot assert" in e for e in CV.validate(c, root)[0]))

    def test_unknown_brief_elicits_and_contradictory_brief_refuses(self):
        c = FIXTURES["worked-examples"]
        rows = CV.decide(c, {"values": {}})["actions"]
        self.assertEqual(rows["full-example-then-problem"]["category"], "elicit")
        rows = CV.decide(c, {"values": {"first_response": "mastered"}})["actions"]     # outside the domain
        self.assertEqual(rows["full-example-then-problem"]["category"], "refuse")
        rows = CV.decide(c, {"values": {"first_response": "weak-reasoning"},
                             "assumptions": {"first_response": "not-started"}})["actions"]
        self.assertEqual(rows["full-example-then-problem"]["category"], "refuse")

    def test_immediate_evidence_does_not_cover_a_delayed_target(self):
        c = FIXTURES["worked-examples"]
        b = copy.deepcopy(brief(c, "full-brief"))
        b["values"]["timing"] = "delayed"
        row = CV.decide(c, b)["actions"]["full-example-then-problem"]
        self.assertIn("worked-example-problem-sequences", {r["claim"] for r in row["out_of_scope"]})

    def test_unsupported_transport_is_labelled_extrapolated(self):
        c = FIXTURES["worked-examples"]
        row = CV.decide(c, brief(c, "intermediate-weak-brief"))["actions"]["full-example-then-problem"]
        self.assertEqual(row["category"], "extrapolated")
        self.assertEqual(row["in_scope"], [])

    def test_untested_branch_stays_untested_with_evidence_in_scope(self):
        c = FIXTURES["worked-examples"]
        row = CV.decide(c, brief(c, "able-learner-brief"))["actions"]["independent-work-or-targeted-help"]
        self.assertTrue(row["in_scope"])
        self.assertEqual(row["category"], "untested-default")

    def test_unknown_or_assisted_aid_cannot_pass_the_mastery_recheck(self):
        m = FIXTURES["mastery-learning"]
        unknown_aid = {"contract": "x", "exits": {"e": {"records": [{"response_task": "new-representative",
                                                                      "assistance": "none", "aid_status": "unknown"}]}}}
        self.assertEqual(CV.compose(unknown_aid, "e", m)["verdict"], "false")
        unrecorded = {"contract": "x", "exits": {"e": {"records": [{"response_task": "new-representative",
                                                                     "assistance": "none"}]}}}
        self.assertEqual(CV.compose(unrecorded, "e", m)["verdict"], "unknown")
        hinted = {"contract": "x", "exits": {"e": {"records": [{"response_task": "example-following",
                                                                 "assistance": "solution-hints", "aid_status": "known"}]}}}
        self.assertEqual(CV.compose(hinted, "e", m)["verdict"], "false")

    def test_limit_exit_carries_no_criterion_into_composition(self):
        m = FIXTURES["mastery-learning"]
        self.assertFalse(m["exits"]["advanced_at_limit"]["asserts_criterion"])
        self.assertEqual(CV.compose(m, "advanced_at_limit", m)["verdict"], "unknown")

    def test_non_identification_is_reported_not_diagnosed(self):
        m = FIXTURES["mastery-learning"]
        d = CV.decide(m, brief(m, "full-brief"))["diagnoses"]
        self.assertIn("non-identified", {x["result"] for x in d})

    def test_normative_constraint_refuses_an_otherwise_supported_action(self):
        f = FIXTURES["formative-assessment"]
        rows = CV.decide(f, brief(f, "no-next-action-brief"))["actions"]
        self.assertTrue(all(r["category"] == "refuse" for r in rows.values()))

    def test_instance_that_leaves_a_guard_slot_open_is_not_bounded(self):
        c = FIXTURES["worked-examples"]
        design = {"realizes": "pattern/worked-examples", "serves": "principle/worked-examples",
                  "action": "full-example-then-problem", "bindings": {"task_structure": "structured"}}
        self.assertTrue(any("unbound" in p for p in CV.instantiate(c, design)))
        design = {"realizes": "pattern/worked-examples", "serves": "principle/spaced-learning",
                  "action": "full-example-then-problem",
                  "bindings": {"task_structure": "structured", "example_checked": "checked", "first_response": "weak-reasoning"}}
        self.assertTrue(any("does not link" in p for p in CV.instantiate(c, design)))


class Issue717(unittest.TestCase):
    """The follow-up review (issue #717): premises, activity and observation roles, scope-aware composition,
    the decision menu with edit-time consequences, and stopping."""

    # 1. premises and counterexamples
    def test_unknown_guard_returns_minimal_sufficient_premises_and_a_counterexample(self):
        c = FIXTURES["worked-examples"]
        row = CV.decide(c, brief(c, "withheld-brief"))["actions"]["full-example-then-problem"]
        self.assertEqual(row["category"], "elicit")
        sets = row["premises"]["sufficient"]
        self.assertIn({"example_checked": "checked", "first_response": "weak-reasoning"}, sets)
        self.assertIn({"example_checked": "checked", "first_response": "not-started"}, sets)
        for a, b in itertools.permutations(sets, 2):          # inclusion-minimal: none contains another
            self.assertFalse(all(b.get(k) == v for k, v in a.items()), (a, b))
        ce = row["premises"]["counterexample"]
        self.assertFalse(CV.holds(c["actions"]["full-example-then-problem"]["guard"], {"task_structure": "structured", **ce}))

    def test_an_assumed_or_defaulted_observation_does_not_settle_a_hard_guard(self):
        c = FIXTURES["worked-examples"]
        b = copy.deepcopy(brief(c, "full-brief"))
        for pv in ("assumption", "public-default", "elicited"):
            b["provenance"] = {"first_response": pv}
            rec = CV.decide(c, b)
            self.assertEqual(rec["actions"]["full-example-then-problem"]["category"], "elicit", pv)
            self.assertIn("first_response", rec["actions"]["full-example-then-problem"]["set_aside"])
        b["provenance"] = {"first_response": "observed"}
        self.assertEqual(CV.decide(c, b)["actions"]["full-example-then-problem"]["category"], "evidence-supported-in-scope")

    def test_a_default_may_fill_a_choice_slot(self):
        c = FIXTURES["worked-examples"]
        b = copy.deepcopy(brief(c, "full-brief"))
        b["provenance"] = {"timing": "public-default", "duration": "elicited"}
        self.assertEqual(CV.decide(c, b)["actions"]["full-example-then-problem"]["category"], "evidence-supported-in-scope")

    def test_conflicting_brief_still_refuses_when_set_aside(self):
        c = FIXTURES["worked-examples"]
        b = {"values": {"first_response": "mastered"}, "provenance": {"first_response": "assumption"}}
        self.assertEqual(CV.decide(c, b)["actions"]["full-example-then-problem"]["category"], "refuse")

    # 2. roles of activities and observations
    def test_activity_roles_and_reactive_reads_are_declared(self):
        we = FIXTURES["worked-examples"]["actions"]["elicit-first-attempt"]
        self.assertEqual(set(we["roles"]), {"informational", "instructional"})
        self.assertTrue(we["observation"]["reactive"])
        self.assertEqual(we["observation"]["when"], "before")
        bad = copy.deepcopy(FIXTURES["worked-examples"])
        bad["actions"]["elicit-first-attempt"]["observation"].pop("reactive")
        self.assertTrue(any("reactive" in e for e in CV.validate(bad)[0]))
        bad["actions"]["elicit-first-attempt"]["roles"] = ["motivational"]
        self.assertTrue(any("roles" in e for e in CV.validate(bad)[0]))

    def test_same_response_different_evidence_scope(self):
        c = FIXTURES["worked-examples"]
        nov = CV.decide(c, brief(c, "full-brief"))["actions"]["full-example-then-problem"]
        mid = CV.decide(c, brief(c, "intermediate-weak-brief"))["actions"]["full-example-then-problem"]
        self.assertEqual((nov["guard"], mid["guard"]), ("true", "true"))
        self.assertEqual((nov["category"], mid["category"]), ("evidence-supported-in-scope", "extrapolated"))

    def test_read_without_action_refuses_while_feedback_and_reobservation_is_supported(self):
        f = FIXTURES["formative-assessment"]
        self.assertTrue(all(r["category"] == "refuse" for r in CV.decide(f, brief(f, "no-next-action-brief"))["actions"].values()))
        row = CV.decide(f, brief(f, "full-brief"))["actions"]["recall-check-with-corrective-feedback"]
        self.assertEqual(row["category"], "evidence-supported-in-scope")
        self.assertTrue(row["next_observation"])

    # 3. composition without composed claims
    def test_workflow_passes_but_the_criterion_claim_is_not_transported(self):
        r = CV.compose(FIXTURES["worked-examples"], "met_local_criterion", FIXTURES["mastery-learning"])
        self.assertEqual(r["verdict"], "true")
        self.assertEqual(r["claims"]["transport"], "unknown")
        self.assertEqual(set(r["claims"]["fields"]), {"target", "horizon"})

    def test_matched_criterion_transports_and_an_altered_one_does_not(self):
        m = FIXTURES["mastery-learning"]
        rec = {"response_task": "new-representative", "assistance": "access-aids", "aid_status": "known",
               "target": "unit-3", "horizon": "delayed"}
        a = {"contract": "x", "exits": {"e": {"asserts_criterion": True, "records": [rec]}}}
        r = CV.compose(a, "e", m)
        self.assertEqual((r["verdict"], r["claims"]["transport"]), ("true", "matched"))   # an access aid is permitted
        a["exits"]["e"]["records"] = [{**rec, "response_task": "repeated-item"}]
        self.assertEqual(CV.compose(a, "e", m)["claims"]["transport"], "mismatched")
        self.assertEqual(CV.compose(m, "advanced_at_limit", m)["claims"]["transport"], "none")

    def test_a_fixed_sequence_contrast_is_not_transported_to_an_adaptive_branch(self):
        c = copy.deepcopy(FIXTURES["worked-examples"])
        c["actions"]["full-example-then-problem"]["history_dependent"] = True
        row = CV.decide(c, brief(c, "full-brief"))["actions"]["full-example-then-problem"]
        self.assertEqual(row["category"], "extrapolated")
        self.assertTrue(row["qualifications"])
        c["actions"]["full-example-then-problem"]["evidence"][1]["design"] = "adaptive"
        self.assertEqual(CV.decide(c, brief(c, "full-brief"))["actions"]["full-example-then-problem"]["category"],
                         "evidence-supported-in-scope")

    # 4. decision menu and edit-time consequences
    def test_menu_offers_feasible_alternatives_with_provenance_not_a_ranking(self):
        c = FIXTURES["worked-examples"]
        m = CV.menu(c, brief(c, "withheld-brief"))
        names = [x["action"] for x in m["candidates"]]
        self.assertGreater(len(names), 1)
        self.assertNotIn("best", json.dumps(m).lower().replace("not a best action", ""))
        for x in m["candidates"]:
            self.assertIn(x["category"], {"elicit", "untested-default", "extrapolated", "evidence-supported-in-scope"})
            self.assertIn("read", x)
        full = CV.menu(c, brief(c, "full-brief"))
        self.assertNotIn("fade-steps-across-unit", [x["action"] for x in full["candidates"]])   # excluded is not offered

    def test_edit_flags_lost_evidence_and_how_to_restore_it(self):
        c = FIXTURES["worked-examples"]
        before = brief(c, "full-brief")
        after = copy.deepcopy(before)
        after["values"]["timing"] = "delayed"
        r = CV.consequences(c, before, after)["actions"]["full-example-then-problem"]
        self.assertIn("worked-example-problem-sequences", r["no_longer_applies"])
        self.assertIn("lower-prior-knowledge-learners-score-higher-with-full-than-completion-worked-examples", r["still_applies"])
        self.assertEqual(r["restore_with"]["worked-example-problem-sequences"], {"timing": ["immediate"]})

    def test_an_edit_to_an_irrelevant_field_invalidates_nothing(self):
        c = FIXTURES["worked-examples"]
        before = brief(c, "full-brief")
        after = copy.deepcopy(before)
        after["values"]["aids_defined"] = "undefined"
        for r in CV.consequences(c, before, after)["actions"].values():
            self.assertEqual(r["no_longer_applies"], [])
            self.assertEqual(r["before"], r["after"])

    # 5. stopping
    def test_stop_kinds_are_distinct_and_a_limit_is_not_criterion_met(self):
        m = FIXTURES["mastery-learning"]
        st = CV.decide(m, brief(m, "full-brief"))["stopping"]
        self.assertEqual({x["kind"] for x in st["stops"]}, {"sufficient-evidence", "budget-or-consent", "advance-with-gap"})
        self.assertTrue(next(x for x in st["stops"] if x["kind"] == "advance-with-gap")["requires"])
        self.assertFalse(m["exits"]["advanced_at_limit"]["asserts_criterion"])
        for cid in ("worked-examples", "formative-assessment"):        # no stop rule on the page: the gap stays
            st = CV.decide(FIXTURES[cid], {"values": {}})["stopping"]
            self.assertTrue(st["nontermination_possible"])
            self.assertEqual(st["stops"], [])

    def test_an_unknown_stop_kind_is_refused(self):
        bad = copy.deepcopy(FIXTURES["mastery-learning"])
        bad["loop"]["stops"][0]["kind"] = "good-enough"
        self.assertTrue(any("stops" in e for e in CV.validate(bad)[0]))


if __name__ == "__main__":
    unittest.main(verbosity=1)
