#!/usr/bin/env python3
"""The report check decides by rule, on quotations that are really there (scripts/report_quality.py).

    python3 scripts/test_report_quality.py
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import report_quality as rq


def vote(kind, *yes, model="m"):
    return {"model": model, "kind": kind, "checks": {c: {"a": "yes" if c in yes else "no"} for c in rq.CHECKS}}


ALL = rq.NEEDS["causal"]


class Decide(unittest.TestCase):
    def test_every_check_met_passes(self):
        self.assertEqual(rq.decide([vote("causal", *ALL)] * 2)[0], "pass")

    def test_no_comparison_fails_and_says_so(self):
        v = vote("causal", *[c for c in ALL if c != "comparison"])
        self.assertEqual(rq.decide([v, v]), ("fail", "causal", ["comparison"]))

    def test_one_vote_each_way_needs_a_third(self):
        short = vote("causal", *[c for c in ALL if c != "alike"])
        self.assertEqual(rq.decide([vote("causal", *ALL), short])[0], "split")
        self.assertEqual(rq.decide([vote("causal", *ALL), short, vote("causal", *ALL)])[0], "pass")
        self.assertEqual(rq.decide([vote("causal", *ALL), short, short]), ("fail", "causal", ["alike"]))

    def test_an_argument_never_passes(self):
        self.assertEqual(rq.decide([vote("argument", *rq.CHECKS)] * 2)[0], "fail")

    def test_readers_who_disagree_on_the_kind_hold_it_to_the_nearest_or_to_a_causal_study(self):
        survey = [vote(k, *rq.NEEDS["descriptive"], "controls") for k in ("descriptive", "associational")]
        self.assertEqual(rq.decide(survey)[0], "split")
        self.assertEqual(rq.decide(survey + [vote("instrument", *rq.EVERY)])[0], "pass")
        self.assertEqual(rq.decide(survey + [vote("causal", *rq.EVERY)])[:2], ("fail", "causal"))

    def test_three_kinds_fail(self):
        self.assertEqual(rq.decide([vote("causal", *ALL), vote("qualitative"), vote("synthesis")])[0], "fail")


class Quotes(unittest.TestCase):
    flat = rq.norm("Schools were randomly assigned to the programme or to usual teaching, and 412 pupils were analysed.")

    def test_a_quotation_must_be_in_the_text(self):
        self.assertTrue(rq.stands({"a": "yes", "q": "randomly assigned to the pro-\ngramme or to usual teaching"}, self.flat))
        self.assertFalse(rq.stands({"a": "yes", "q": "randomly assigned by a computer to the programme"}, self.flat))
        self.assertFalse(rq.stands({"a": "yes", "q": ""}, self.flat))
        self.assertFalse(rq.stands({"a": "no", "q": "randomly assigned to the programme or to usual"}, self.flat))

    def test_an_ellipsis_joins_words_that_are_both_there(self):
        self.assertTrue(rq.stands({"a": "yes", "q": "Schools were randomly assigned ... 412 pupils were analysed"}, self.flat))
        self.assertFalse(rq.stands({"a": "yes", "q": "Schools were randomly assigned ... 900 pupils were dropped"}, self.flat))


class Names(unittest.TestCase):
    def test_names_are_masked(self):
        for n in ("Mathematica", "Education Endowment Foundation", "MDRC"):
            self.assertNotIn(n, rq.mask(f"This report by {n} describes a trial."))


class SameReport(unittest.TestCase):
    def test_a_series_number_is_the_same_report_and_a_snapshot_is_not(self):
        from eval.source_lists import same_report
        a = "The Late Pretest Problem in Trials"
        for x in ("", ".", ". NCEE 2009-4033", ". Final Report. NCEE 2016-4004A", ". REL 2022-124"):
            self.assertTrue(same_report(a, a + x), x)
        for x in (". Study Snapshot. NCES 2021-012", ". Appendixes. REL 2022-124", ". Research Brief", " of Mathematics"):
            self.assertFalse(same_report(a, a + x), x)


class Claims(unittest.TestCase):
    have = {"a": {"verdict": "pass"}, "b": {"verdict": "fail"}}

    def test_one_sound_report_is_enough_and_an_unjudged_one_decides_nothing(self):
        self.assertEqual(rq.standing_of(["a", "b"], self.have), "pass")
        self.assertEqual(rq.standing_of(["b"], self.have), "fail")
        self.assertIsNone(rq.standing_of(["b", "unseen"], self.have))
        self.assertIsNone(rq.standing_of([], self.have))


if __name__ == "__main__":
    unittest.main()
