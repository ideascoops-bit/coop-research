#!/usr/bin/env python3
"""Tests for the helper checks. Run directly: python3 tools/test_skills.py"""
import unittest

import skills


class SkillsTest(unittest.TestCase):
    def setUp(self):
        self.good = skills.load()
        self.name, self.text = next(iter(self.good.items()))

    def test_ours_are_fine(self):
        self.assertGreaterEqual(len(self.good), 4)
        self.assertEqual(skills.problems(self.good), [])

    def test_mistakes_are_caught(self):
        for old, new in ((f"name: {self.name}", "name: Wrong Name"), ("description: ", "description: " + "x" * 1024),
                         (skills.RULES, "## Something else"), ("docs/claims.md", "docs/missing.md"), ("review-claim.md", "missing.md")):
            self.assertIn(old, self.text)
            self.assertTrue(skills.problems({self.name: self.text.replace(old, new)}), new)

    def test_rules_must_be_the_same_everywhere(self):
        changed = dict(self.good, **{self.name: self.text + "- One more rule\n"})
        self.assertIn("the shared rules differ between helpers", skills.problems(changed))


if __name__ == "__main__":
    unittest.main()
