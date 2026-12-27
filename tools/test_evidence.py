"""Tests for the evidence rules. All submissions here are made up for testing."""
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evidence as e

UNITS = {"N": {"kind": "number"}, "V": {"kind": "verdict"}}


def entry(**changes):
    base = {"unit": "N", "contributor": "ann", "date": "2026-01-01", "finding": 0.08,
            "source_url": "https://example.org/a", "quote": "profit was eight percent of sales",
            "opened_source": True, "ai_model": "none"}
    return {**base, **changes}


class EvidenceTest(unittest.TestCase):
    def test_good_entry_has_no_problems(self):
        self.assertEqual(e.problems(entry(), UNITS), [])

    def test_bad_entries_are_rejected(self):
        for change in ({"opened_source": False}, {"quote": "eight percent"}, {"finding": "high"},
                       {"finding": True}, {"source_url": "a book"}, {"unit": "missing"},
                       {"unit": "V", "finding": "maybe"}):
            self.assertTrue(e.problems(entry(**change), UNITS), change)
        self.assertTrue(e.problems({"unit": "N"}, UNITS))
        self.assertTrue(e.problems(None, UNITS))

    def test_one_person_cannot_settle_a_unit(self):
        self.assertEqual(e.status([entry(), entry(contributor="Ann ", source_url="https://example.org/b")]),
                         "needs a second check")

    def test_same_ai_and_same_source_is_not_independent(self):
        a, b = entry(ai_model="X"), entry(contributor="bob", ai_model="x")
        self.assertEqual(e.status([a, b]), "needs a second check")
        self.assertEqual(e.status([a, {**b, "ai_model": "Y"}]), "settled")
        self.assertEqual(e.status([a, {**b, "source_url": "https://example.org/b"}]), "settled")

    def test_agreement_and_dispute(self):
        self.assertEqual(e.status([entry(), entry(contributor="bob", finding=0.085)]), "settled")
        self.assertEqual(e.status([entry(), entry(contributor="bob", finding=0.02)]), "disputed")

    def test_small_shares_can_agree(self):
        self.assertTrue(e.agree(entry(finding=0.0), entry(finding=0.004)))
        self.assertFalse(e.agree(entry(finding=0.01), entry(finding=0.02)))

    def test_two_unclear_verdicts_do_not_settle(self):
        a = entry(unit="V", finding="unclear")
        self.assertEqual(e.status([a, {**a, "contributor": "bob"}]), "disputed")

    def test_folder_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "units.yaml").write_text(yaml.safe_dump({"units": [{"id": "N", "kind": "number"}]}))
            (root / "wrong").mkdir()
            (root / "wrong" / "ann.yaml").write_text(yaml.safe_dump(entry()))
            _, state, errors = e.load(root / "units.yaml", root)
            self.assertEqual((state["N"], len(errors)), ("open", 1))


if __name__ == "__main__":
    unittest.main()
