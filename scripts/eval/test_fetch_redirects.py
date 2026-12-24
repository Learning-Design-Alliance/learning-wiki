#!/usr/bin/env python3
"""Every address a download is redirected through is checked, not only the first (fetch_article._guarded_get).

    python3 scripts/eval/test_fetch_redirects.py
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.eval import compliance, fetch_article as fa


class Reply:
    def __init__(self, location=None):
        self.headers = {"Location": location} if location else {}
        self.is_redirect = bool(location)
        self.status_code = 302 if location else 200


class Redirects(unittest.TestCase):
    def run_with(self, replies, refuse=""):
        """Fetch https://a.org/x with these replies; returns the addresses checked and those requested."""
        checked, asked = [], []

        def guard(url):
            checked.append(url)
            if refuse and refuse in url:
                raise compliance.ComplianceError(url)

        def get(self, url, **kw):
            asked.append(url)
            return replies.pop(0)

        with mock.patch.object(compliance, "guard", guard), mock.patch.object(fa.requests.Session, "get", get):
            try:
                fa._guarded_get("https://a.org/x")
            except compliance.ComplianceError:
                pass
        return checked, asked

    def test_every_hop_is_checked(self):
        checked, asked = self.run_with([Reply("https://b.org/y"), Reply("/z"), Reply()])
        self.assertEqual(checked, ["https://a.org/x", "https://b.org/y", "https://b.org/z"])
        self.assertEqual(asked, checked)

    def test_a_refused_hop_is_never_requested(self):
        _, asked = self.run_with([Reply("https://refuses.org/y"), Reply()], refuse="refuses.org")
        self.assertEqual(asked, ["https://a.org/x"])

    def test_a_loop_ends(self):
        with self.assertRaises(fa.requests.TooManyRedirects):
            self.run_with([Reply("https://a.org/x")] * 20)


if __name__ == "__main__":
    unittest.main()
