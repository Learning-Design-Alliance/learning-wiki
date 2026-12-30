#!/usr/bin/env python3
"""The exception for figures read out of published articles, and that it stays narrow.

Takes the synthetic benchmark release and puts it under a protocol whose basis does
not relax the AI-processing check, as a release over several corpora would be."""
import copy
import sys
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import research_lib as RL  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BLOCK = {"individual_records": False, "article_column": "doi", "place_column": "table",
         "ai_reading": "SYNTHETIC. An AI session read the articles."}


def load(p):
    return yaml.safe_load((ROOT / "research" / p).read_text(encoding="utf-8"))


class PublishedGroupResults(unittest.TestCase):
    def setUp(self):
        self.rel = load("releases/example-open-corpus-benchmark/1.0.0.yaml")
        self.proto = load("protocols/example-open-corpus-secondary-use/1.0.0.yaml")
        self.proto["consent"]["sources_uniformly_governed"] = False
        self.data = self.rel["datasets"][0]
        self.data["identifiability"] = "aggregate"
        self.data["published_group_results"] = copy.deepcopy(BLOCK)

    def refused(self):
        issues = []
        RL.check_release_against_protocol(self.rel, "r", self.proto, issues)
        return [i for i in issues if "ai_processing" in str(i)]

    def shape(self):
        issues = []
        RL._validate_datasets(self.rel["datasets"], "r", issues)
        return [i for i in issues if "published_group_results" in str(i)]

    def test_passes_when_every_condition_holds(self):
        self.assertEqual(self.refused(), [])
        self.assertEqual(self.shape(), [])

    def test_refused_without_the_block(self):
        del self.data["published_group_results"]
        self.assertTrue(self.refused())

    def test_each_condition_is_needed(self):
        for f in BLOCK:
            with self.subTest(missing=f):
                self.data["published_group_results"] = {k: v for k, v in BLOCK.items() if k != f}
                self.assertTrue(self.refused())
                self.assertTrue(self.shape())

    def test_wrong_values_are_refused(self):
        for change in ({"individual_records": True}, {"individual_records": "no"},
                       {"individual_records": 0}, {"ai_reading": "  "}, {"place_column": "doi"}, {"note": "x"}):
            with self.subTest(change=change):
                self.data["published_group_results"] = {**BLOCK, **change}
                self.assertTrue(self.refused())
                self.assertTrue(self.shape())
        for block in (True, None, "yes", []):
            with self.subTest(block=block):
                self.data["published_group_results"] = block
                self.assertTrue(self.refused())
                self.assertTrue(self.shape())

    def test_only_results_of_groups(self):
        for level in ("identified", "pseudonymised", "deidentified"):
            with self.subTest(level=level):
                self.data["identifiability"] = level
                self.assertTrue(self.refused())
                self.assertTrue(self.shape())

    def test_one_table_of_records_among_the_inputs_is_enough_to_refuse(self):
        other = copy.deepcopy(self.data)
        other.update(id="records", identifiability="deidentified")
        del other["published_group_results"]
        self.rel["datasets"].append(other)
        self.rel["analyses"][0]["inputs"].append("records")
        self.assertTrue(self.refused())

    def test_an_input_that_does_not_resolve_is_refused(self):
        self.rel["analyses"][0]["inputs"].append("nowhere")
        self.assertTrue(self.refused())


if __name__ == "__main__":
    unittest.main()
