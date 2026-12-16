"""Stdlib tests for the cold email formula entry."""

import unittest

from main import ENTRY, self_check


class EntryTest(unittest.TestCase):
    def test_self_check_passes(self):
        self_check(ENTRY)

    def test_within_character_gate(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 1000)
        self.assertTrue(ENTRY.strip())

    def test_formula_parts_present(self):
        for part in ("SUBJECT", "OPENER", "FOLLOW-UP", "15-minute look"):
            self.assertIn(part, ENTRY)


if __name__ == "__main__":
    unittest.main()
