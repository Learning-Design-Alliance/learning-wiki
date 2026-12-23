"""Tests for merge_batches.keep_both: the current side's wording wins, the batch's own list items survive."""
import unittest

import merge_batches as mb


class KeepBoth(unittest.TestCase):
    def test_wording_and_added_items(self):
        base = "# T\n\n- [Old title](../claims/a.md) [+M]\n\n## End\n"
        ours = "# T\n\n- [Corrected title](../claims/a.md) [+W]\n\n## End\n"
        theirs = "# T\n\n- [Old title](../claims/a.md) [+S]\n- [New](../claims/b.md) [+M]\n\n## End\n"
        text, kept = mb.keep_both(ours, base, theirs)
        self.assertEqual(text, "# T\n\n- [Corrected title](../claims/a.md) [+W]\n- [New](../claims/b.md) [+M]\n\n## End\n")
        self.assertEqual(kept, 1)

    def test_item_ours_removed_stays_removed(self):
        base = "x\n- [A](a.md)\n- [B](b.md)\ny\n"
        ours = "x\n- [A](a.md)\ny\n"
        theirs = "x\n- [A](a.md)\n- [B, relabelled](b.md)\n- [C](c.md)\ny\n"
        text, _ = mb.keep_both(ours, base, theirs)
        self.assertNotIn("(b.md)", text)
        self.assertIn("- [C](c.md)", text)


if __name__ == "__main__":
    unittest.main()
