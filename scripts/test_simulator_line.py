#!/usr/bin/env python3
"""Tests for the one labelled simulator line a page may carry (simulator_line_lib.py, maintainer 2026-12-23).

1. The form: every allowed line passes, and every planted failure is refused.
2. Nothing counts it: a small copy of the wiki (real pages, their cited claims) is built twice, with and without
   the line, every evidence tool is run on both, and every file they write must be the same byte for byte. A planted
   control, a line that cites a claim with a support marker, must change those files, or the comparison could not fail;
   lint refuses that line.

The claim index and the pooled estimates are read from claim pages, which may not carry the line; they are run too. The
two tools that hand a page's evidence to a model are tested on what they would send.

Every version, share and prediction here is made up. Takes about 5 seconds.

    python3 scripts/test_simulator_line.py
"""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import contract_view as CV  # noqa: E402
import lint  # noqa: E402
import simulator_line_lib as SL  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GOOD = SL.line("agrees with this page", "9.9.9", "made-up practice A leads to better later recall than B", 50)
HEAD = "---\ntype: principle\ntitle: T\nsources:\n  - id: a\n---\n\n# T\n\n> **Principle** · [All principles](index.md)\n> **Evidence** · no claims cited\n\n"


def page(line, before="## Description\n\nSome text.\n\n", after="\n\n## Related Principles\n\n- none\n", head=HEAD):
    return head + before + line + after


class Form(unittest.TestCase):
    def test_allowed(self):
        for folder in SL.FOLDERS:
            for stance in SL.STANCES:
                for share in (0, 7, 100):
                    ln = SL.line(stance, "9.10.11", "A leads to better recall than B 30 days later", share)
                    self.assertEqual(SL.problems(page(ln), folder), [], ln)

    def test_page_without_a_line_is_untouched(self):
        for text in (page("Surgeons practised on a simulator; its prediction was poor."),
                     page("See [e-learning plus simulator training](../claims/e-learning-simulator-training.md) [+W]")):
            self.assertEqual(SL.problems(text, "principles"), [])

    def test_line_refuses_to_write_a_bad_line(self):
        for args in (("agrees with this page", "9.9", "A beats B", 50), ("agrees", "9.9.9", "A beats B", 50),
                     ("agrees with this page", "9.9.9", "A beats B by g = 0.4", 50),
                     ("agrees with this page", "9.9.9", "A beats B", 101)):
            with self.assertRaises(ValueError):
                SL.line(*args)

    def test_planted_failures(self):
        swap = lambda a, b: GOOD.replace(a, b, 1)  # noqa: E731
        beats = "made-up practice A leads to better later recall than B"
        planted = {
            "no version": swap("[9.9.9]", "[latest]"),
            "version and tag differ": swap("/tree/v9.9.9", "/tree/v9.9.8"),
            "links a branch": swap("/tree/v9.9.9", "/tree/main"),
            "no share": swap(", in 50% of its plausible settings", ""),
            "share over 100": swap("50%", "150%"),
            "share in words": swap("50%", "most"),
            "no stance": swap(" agrees with this page ·", ""),
            "another stance": swap("agrees with this page", "supports this page"),
            "no closing sentence": swap(" " + SL.ENDING, ""),
            "claims to be evidence": swap(SL.ENDING, "This supports the page."),
            "text after the line": GOOD + " It also helps transfer.",
            "no label": swap("> **Simulator prediction** · ", ""),
            "near-miss label": "> **Simulated prediction** · A beats B.",
            "names the simulator in prose": "LearnerSim also finds that A beats B.",
            "claim link": swap(beats, "A beats B ([claim](../claims/x.md))"),
            "support marker": swap(beats, "A beats B [+S]"),
            "bare polarity marker": swap(beats, "A beats B [~]"),
            "DOI": swap(beats, "A beats B, 10.1234/abcd"),
            "evidence code": swap(beats, "A beats B `q4 i2`"),
            "effect size": swap(beats, "A beats B by g = 0.4"),
            "standard deviations": swap(beats, "A beats B by half an SD"),
            "percentage gain": swap(beats, "A beats B by 12%"),
        }
        for name, ln in planted.items():
            self.assertNotEqual(ln, GOOD, name)
            self.assertTrue(SL.problems(page(ln), "principles"), name)

    def test_planted_wrong_places(self):
        planted = {
            "two lines": (page(GOOD + "\n\n" + GOOD), "principles"),
            "under Claims": (page(GOOD, "## Description\n\nx\n\n### Claims\n\n"), "principles"),
            "under Key Sources": (page(GOOD, "## Key Sources\n\n"), "principles"),
            "under Evidence": (page(GOOD, "## Evidence and qualifications\n\n"), "patterns"),
            "in the situation table's section": (page(GOOD, "## Fitting the design to a situation\n\n"), "principles"),
            "in the banner block": (page("## Description", GOOD + "\n\n"), "principles"),
            "joined to a paragraph": (page(GOOD, "## Description\n\nSome text.\n"), "principles"),
            "joined to the next": (page(GOOD, after="\nMore text.\n"), "principles"),
            "in a code block": (page(GOOD, "## Description\n\n```\n\n", "\n\n```\n"), "principles"),
            "in the frontmatter": (page("x", head=HEAD.replace("id: a", "id: a\n    title: LearnerSim run")), "principles"),
            "on a claim page": (page(GOOD), "claims"),
            "on a design page": (page(GOOD), "designs"),
            "on a hypothesis page": (page(GOOD, head=HEAD.replace("title: T", "title: T\nhypothesis: simulated")), "principles"),
        }
        for name, (text, folder) in planted.items():
            self.assertTrue(SL.problems(text, folder), name)

    def test_lint_runs_the_check(self):
        self.assertIs(lint.CHECKS["simulator_lines"], lint.check_simulator_lines)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "principles").mkdir()
            pages = {}
            for name, ln in (("good", GOOD), ("bad", GOOD.replace("50%", "most"))):
                pages[name] = root / "principles" / f"{name}.md"
                pages[name].write_text(page(ln), encoding="utf-8")
            pages["CLAUDE"] = root / "CLAUDE.md"     # a root document may print the form
            pages["CLAUDE"].write_text(page(GOOD), encoding="utf-8")
            old, lint.WIKI_ROOT = lint.WIKI_ROOT, root
            try:
                found = lint.check_simulator_lines(pages)
            finally:
                lint.WIKI_ROOT = old
        self.assertEqual([f["file"] for f in found], ["principles/bad.md"])
        self.assertFalse(found[0].get("warning"))

    def test_a_contract_cannot_quote_it(self):
        secs = CV.sections(page(GOOD))
        self.assertEqual(CV.check_source({"anchor": "Description", "quote": "Some text."}, secs, "x", True), [])
        self.assertTrue(CV.check_source({"anchor": "Description", "quote": "practice A leads to better later recall"},
                                        secs, "x", True))

    def test_the_line_is_not_sent_to_a_model(self):
        """What draft_contracts and find_page_syntheses would send holds the page's text and not the line."""
        import draft_contracts as DC
        import find_page_syntheses as FP
        from scripts.eval import openrouter_client as oc
        sent = []

        class Stop(Exception):
            pass

        def generate(model, system, prompt, *a, **k):
            sent.append(prompt)
            raise Stop

        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "principles" / "t.md"
            f.parent.mkdir()
            f.write_text(page(GOOD), encoding="utf-8")
            old = CV.page_path, oc.generate, FP.WIKI_ROOT
            CV.page_path, oc.generate, FP.WIKI_ROOT = (lambda view: f), generate, Path(d)
            try:
                with self.assertRaises(Stop):
                    DC.draft("principle/t", "m", "k", 1, ("", ""), "", "")
                sent.append(FP.page_text("principles/t"))
            finally:
                CV.page_path, oc.generate, FP.WIKI_ROOT = old
        self.assertEqual(len(sent), 2)
        for text in sent:
            self.assertIn("Some text.", text)
            self.assertNotIn("LearnerSim", text)


# Every deterministic tool that reads pages and writes or prints evidence: markers, counts, profiles, indexes.
TOOLS = (["add_evidence_summary.py", "--apply"], ["cap_evidence_markers.py", "--apply"],
         ["sync_evidence_codes.py", "--apply"], ["build_reverse_index.py"], ["add_evidence_profile.py", "--apply"],
         ["build_wiki_index.py"], ["build_situation_index.py"], ["build_claim_index.py"], ["build_evidence_report.py"],
         ["build_check_report.py"], ["build_pooled_estimates.py"], ["check_evidence_markers.py", "--full"])
GRAPH = ("import sys; sys.path.insert(0, 'scripts'); import graph_search as G; from pathlib import Path; "
         "g = G.load(Path('.').resolve()); print(sorted(g.nodes.items(), key=str)); "
         "print(sorted(map(str, vars(g).items())) and sorted((k, str(v)) for k, v in vars(g).items() if k != 'meta'))")
PAGES = ("principles/retrieval-practice.md", "patterns/spaced-learning.md")
CLAIM_RE = re.compile(r"\]\(\.\./claims/([a-z0-9-]+)\.md\)")
DATA = ("README.md", "evidence-dimensions.json", "evidence-scales.json", "eval/kind-rigor", "eval/pooled", "eval/claim-index")


class NothingCountsIt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.base = Path(cls.tmp.name) / "base"
        shutil.copytree(ROOT / "scripts", cls.base / "scripts",
                        ignore=shutil.ignore_patterns("__pycache__", "sweep", "eval", "test_*"))
        for item in DATA:
            src, dst = ROOT / item, cls.base / item
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src, dst) if src.is_dir() else shutil.copy(src, dst)
        cited = []
        for p in PAGES:
            (cls.base / p).parent.mkdir(exist_ok=True)
            shutil.copy(ROOT / p, cls.base / p)
            text = re.sub(r"<!--.*?-->", "", (ROOT / p).read_text(encoding="utf-8"), flags=re.S)
            cited += list(dict.fromkeys(CLAIM_RE.findall(text)))[:15]
        (cls.base / "claims").mkdir()
        for c in dict.fromkeys(cited):
            if (ROOT / "claims" / f"{c}.md").exists():
                shutil.copy(ROOT / "claims" / f"{c}.md", cls.base / "claims")
        # The control's claim: on disk, cited by no copied page.
        cls.uncited = "zz-control-claim"
        first = next((cls.base / "claims").glob("*.md"))
        (cls.base / "claims" / f"{cls.uncited}.md").write_text(
            re.sub(r"^(?:aliases|moved_from):.*\n", "", first.read_text(encoding="utf-8"), flags=re.M)
            .replace(f"id: {first.stem}", f"id: {cls.uncited}"), encoding="utf-8")
        cls.without = cls.outputs("without", None)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    @classmethod
    def outputs(cls, name, extra):
        """Run every tool on a copy whose pages carry `extra` as a paragraph of the first section; return what the
        tools printed and every file in the copy, with `extra` itself taken back out of the pages."""
        root = Path(cls.tmp.name) / name
        shutil.copytree(cls.base, root)
        for p in PAGES if extra else ():
            text = (root / p).read_text(encoding="utf-8")
            new = re.sub(r"(\n## [^\n]+\n\n)", lambda m: m.group(1) + extra + "\n\n", text, count=1)
            assert new != text, p
            (root / p).write_text(new, encoding="utf-8")
        out = {}
        for cmd in [[f"scripts/{t[0]}", *t[1:]] for t in TOOLS] + [["-c", GRAPH]]:
            r = subprocess.run([sys.executable, "-B", *cmd], cwd=root, capture_output=True, text=True, timeout=120)
            if r.returncode:
                raise AssertionError(f"{cmd[0]} failed on the small wiki, so it was not tested: {r.stderr[-400:]}")
            out["printed by " + cmd[0]] = r.stdout.replace(str(root), "")
        for f in sorted(root.rglob("*")):
            if f.is_file() and "scripts" not in f.relative_to(root).parts:
                text = f.read_text(encoding="utf-8", errors="replace")
                rel = str(f.relative_to(root))
                out[rel] = text.replace(extra + "\n\n", "", 1) if extra and rel in PAGES else text
        return out

    def changed(self, name, extra):
        got = self.outputs(name, extra)
        return sorted(k for k in set(got) | set(self.without) if got.get(k) != self.without.get(k))

    def test_the_tools_had_evidence_to_count(self):
        self.assertIn("retrieval-practice", self.without["reverse-index.json"])
        for p in PAGES:
            self.assertRegex(self.without[p], r"> \*\*Evidence\*\* · \d+ claims? \(")

    def test_same_outputs_with_the_line(self):
        for i, stance in enumerate(SL.STANCES):
            ln = SL.line(stance, "9.9.9", "made-up practice A leads to better later recall than B", 100)
            for p in PAGES:
                text = (ROOT / p).read_text(encoding="utf-8")
                placed = re.sub(r"(\n## [^\n]+\n\n)", lambda m: m.group(1) + ln + "\n\n", text, count=1)
                self.assertEqual(SL.problems(placed, p.split("/")[0]), [], p)
            self.assertEqual(self.changed(f"with{i}", ln), [])

    def test_control_a_line_that_cites_a_claim_is_counted_and_refused(self):
        bad = GOOD.replace("than B", f"than B ([control](../claims/{self.uncited}.md) [+S])")
        got = self.changed("control", bad)
        for want in ("reverse-index.json", *PAGES):
            self.assertIn(want, got)
        self.assertTrue(SL.problems(page(bad), "principles"))


if __name__ == "__main__":
    unittest.main()
