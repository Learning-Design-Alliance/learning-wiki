#!/usr/bin/env python3
"""Tests for the claim scope index (build_claim_index.py) and the MCP server's scope tools.

    python3 scripts/test_claim_index.py
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_claim_index as bci  # noqa: E402
import mcp_server  # noqa: E402


class Effects(unittest.TestCase):
    def test_named_metrics_as_printed(self):
        got = {(e["metric"], e["value"]) for e in bci.parse_effects("d = 0.45, partial η² = .12, OR = 2.3")}
        self.assertIn(("d", 0.45), got)
        self.assertIn(("OR", 2.3), got)
        self.assertTrue(any(m == "partial_eta2" for m, _ in got))

    def test_ci_with_and_without_brackets(self):
        for text in ("g = 0.61, 95% CI [0.40, 0.82]", "g = 0.61 (95% CI 0.40 to 0.82)", "g = 0.61, 95% CI 0.40-0.82"):
            e = [x for x in bci.parse_effects(text) if x["metric"] == "g"]
            self.assertTrue(e and e[0]["ci"], text)

    def test_unicode_minus_and_no_conversion(self):
        e = bci.parse_effects("TBL SMD = 2.77; SBL (2.64, 95% CI 1.28–4.00)")
        self.assertIsNone(e[0]["ci"])                    # the interval belongs to 2.64
        e = bci.parse_effects("g = 0.50, k = 159, p < .001, 95% CI [0.42, 0.58]")
        self.assertEqual(e[0]["ci"], [0.42, 0.58])
        for text in ("d = 0.566, p < .001, with a 95% CI of 0.437 to 0.694", "g = 0.566 (95% CrI = 0.437 to 0.694)",
                     "SMD 0.566, 95% CI 0.437-0.694; P = 0.08"):
            self.assertEqual(bci.parse_effects(text)[0]["ci"], [0.437, 0.694], text)
        e = bci.parse_effects("d = −0.30")
        self.assertEqual(e[0]["value"], -0.3)        # the printed number, never converted
        self.assertEqual(e[0]["metric"], "d")

    def test_in_page(self):
        self.assertTrue(bci.number_in(0.45, "an effect of d = .45 on recall"))
        self.assertFalse(bci.number_in(0.45, "an effect of d = 0.54"))


class PopulationBand(unittest.TestCase):
    def test_age_decides_school(self):
        self.assertEqual(bci.population_band("child", "?", ""), "pre-k-12")

    def test_words(self):
        self.assertEqual(bci.population_band("adult", "?", "120 undergraduates in psychology"), "postsecondary")
        self.assertEqual(bci.population_band("?", "?", "sixth and eighth graders"), "pre-k-12")
        self.assertEqual(bci.population_band("?", "?", "pre-service teachers"), "postsecondary")
        self.assertEqual(bci.population_band("adult", "?", "hospital nurses"), "adult-workplace")

    def test_never_defaulted(self):
        self.assertEqual(bci.population_band("?", "?", "participants completed two sessions"), "unknown")

    def test_two_bands_mixed(self):
        self.assertEqual(bci.population_band("?", "?", "high school and college students"), "mixed")

    def test_adult_drops_school_words(self):
        self.assertEqual(bci.population_band("adult", "?", "elementary teachers in-service"), "adult-workplace")


class Current(unittest.TestCase):
    entry = ("text", "k1", "doi:10.1/x")

    def test_exact_key(self):
        self.assertTrue(bci.current({"key": "k1", "basis": "entry"}, self.entry))

    def test_entry_basis_does_not_survive_rewrite(self):
        self.assertFalse(bci.current({"key": "k0", "basis": "entry", "source": ""}, self.entry))

    def test_abstract_same_doi(self):
        self.assertTrue(bci.current({"key": "k0", "basis": "abstract", "source": "doi:10.1/x"}, self.entry))
        self.assertFalse(bci.current({"key": "k0", "basis": "abstract", "source": "doi:10.1/y"}, self.entry))

    def test_full_text_same_anchor(self):
        self.assertTrue(bci.current({"key": "k0", "basis": "full text", "source": "jrnl-1"}, self.entry))

    def test_removed_entry(self):
        self.assertFalse(bci.current({"key": "k1", "basis": "full text"}, None))


class Expand(unittest.TestCase):
    def test_round_trip_and_scope(self):
        row = ["smith-2020", "spacing", "retention", "delayed", "+", "rct", "classroom", "weeks", "adult", "?",
               "verbal-association", "postsecondary", 1, "abstract", [["d", 0.5, "", 1]]]
        x = bci.expand({"id": "c", "f": [row]})
        f = x["findings"][0]
        self.assertEqual(f["timing"], "delayed")
        self.assertTrue(f["quote_ok"])
        self.assertEqual(f["effects"], [{"metric": "d", "value": 0.5, "ci": "", "in_page": True}])
        self.assertEqual(x["scope"]["expertise"], [])           # "?" is not a stated value
        self.assertEqual(x["scope"]["population_band"], ["postsecondary"])
        self.assertEqual(len(bci.ROW), len(row))


class Committed(unittest.TestCase):
    def test_schema_matches_code(self):
        sch = json.loads((bci.OUT / "SCHEMA.json").read_text(encoding="utf-8"))
        self.assertEqual(sch["row"], list(bci.ROW))
        self.assertEqual(sch["effect_row"], list(bci.EFFECT_ROW))

    def test_rows_have_schema_width(self):
        shard = next(iter(sorted(bci.OUT.glob("*.ndjson"))))
        for line in shard.read_text(encoding="utf-8").splitlines()[:50]:
            for row in json.loads(line)["f"]:
                self.assertEqual(len(row), len(bci.ROW))


class Server(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.wiki = mcp_server.Wiki(bci.WIKI_ROOT)
        rec = json.loads(next(iter(sorted(bci.OUT.glob("*.ndjson")))).read_text(encoding="utf-8").splitlines()[0])
        cls.slug = rec["id"]

    def test_claim_scope_reads_index(self):
        rows = self.wiki.claim_scope(self.slug)
        self.assertTrue(rows)
        self.assertIn("population_band", rows[0])

    def test_fetch_carries_scope(self):
        out = mcp_server.tool_fetch(self.wiki, f"claim/{self.slug}")
        self.assertEqual(out["metadata"]["scope"]["findings"], len(self.wiki.claim_scope(self.slug)))
        self.assertIn("note", out["metadata"]["scope"])

    def test_bad_scope_field_refused(self):
        with self.assertRaises(mcp_server.ToolError):
            mcp_server.tool_search(self.wiki, "feedback", scope={"colour": "blue"})

    def test_scoped_search_every_field_in_one_finding(self):
        want = {"population_band": "postsecondary", "timing": "delayed"}
        out = mcp_server.tool_search(self.wiki, "retrieval practice", scope=want, limit=20)
        self.assertEqual(out["kinds"], ["claim"])
        for r in out["results"]:
            rows = self.wiki.claim_scope(r["id"].partition("/")[2])
            self.assertTrue(any(x["population_band"] == "postsecondary" and x["timing"] == "delayed" for x in rows))


if __name__ == "__main__":
    unittest.main()
