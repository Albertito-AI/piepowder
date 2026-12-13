import unittest

from domain import analyse, EXAMPLE


class SensitivityTests(unittest.TestCase):
    def test_different_margins_do_not_resolve_ambiguity(self):
        r = analyse(EXAMPLE)
        self.assertEqual(r["status"], "UNKNOWN")
        self.assertEqual(r["readings"]["all_sampled"]["correct_minus_minimum"], -8)
        self.assertEqual(r["readings"]["exclude_flagged"]["correct_minus_minimum"], 8)
        self.assertEqual(r["flagged_minus_permitted"], -3)

    def test_empty_denominator(self):
        r = analyse(dict(EXAMPLE, correct=0, incorrect=0, flagged_unresolvable=1000,
                         denominator="exclude_flagged"))
        self.assertEqual(r["reason"], "zero_denominator")
        self.assertFalse(r["readings"]["all_sampled"]["reachable_with_fixed_flags"])

    def test_contested_missing_conflicting_abstain(self):
        for state in ["missing", "contested", "conflicting"]:
            r = analyse(dict(EXAMPLE, evidence_state=state))
            self.assertNotIn("readings", r)
            self.assertEqual(r["status"], "UNKNOWN")

    def test_inconsistent_counts(self):
        with self.assertRaises(ValueError):
            analyse(dict(EXAMPLE, incorrect=9))
