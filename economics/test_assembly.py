#!/usr/bin/env python3
"""Tests for the health assembly model. Run directly: python3 economics/test_assembly.py"""
import unittest

import assembly as a


class AssemblyTest(unittest.TestCase):
    def setUp(self):
        self.i = a.load()

    def test_by_hand(self):
        self.assertAlmostEqual(a.cost(self.i), 50 * (8 * 60 + 6 * 60 + 120 + 100))
        self.assertAlmostEqual(a.saved(self.i, 1000, 0.40), 600_000)

    def test_clinic_gets_nothing_without_an_agreement(self):
        for r in a.REDUCTIONS:
            self.assertAlmostEqual(a.net(self.i, 1000, r, 0), -a.cost(self.i))

    def test_needed_share_breaks_even(self):
        for r in a.REDUCTIONS:
            self.assertAlmostEqual(a.net(self.i, 1000, r, a.share_needed(self.i, 1000, r)), 0)


if __name__ == "__main__":
    unittest.main()
